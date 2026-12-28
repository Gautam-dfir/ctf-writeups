# Relic Duel 2 — solve, proof, simulation, and strategy report

**Challenge:** CTFd #96, 200 pts, `web` / `gamehacking`
**Flag recovered live:** `idk{pr3d1ct4bl3_d34l3r_lcg_354000a5}`
**Status:** appended to `../flag.md` under Web; **not submitted to CTFd**.

## 1. Executive result

* Live **20-match medium-mode run** completed with `BID 10` every round using the
  **double-RESUME pending-round bug**: final server state was
  `match=20 round=10 score=48-0 streak=20/20 hand=1..10`, followed by
  `FLAG idk{pr3d1ct4bl3_d34l3r_lcg_354000a5}`.
* Full live log with per-round timestamps: `relic_live_run.log`
  (200 rounds, 400 takeover connections).
* The bug restores card `10` after every bid, so the player always bids `10`.
  The Dealer must spend its own `10` exactly once, tying that one round for no
  points. Every other Dealer card is below `10`, so the player wins every other
  relic. Therefore:
  * Dealer score = `0`;
  * player score = `55 - r10 >= 45`, where `r10` is the value of the relic tied
    by the Dealer's `10`;
  * qualification is deterministic, and 20 consecutive wins are guaranteed.
* The exploit gives the same player-score distribution as a full-information
  oracle that sees the Dealer's pending bid; the oracle proves the `45`-point
  threshold is exactly tight (`55 - 10 = 45`).
* Supporting 100,000-match benchmarks, visible-state advisor examples, exact Dealer
  math, and the unfinished exact DP are documented below.

### Evidence status

| Claim | Evidence |
|---|---|
| Rules, scoring, medium target/streak threshold, Dealer weights, LCG constants, state offsets, RESUME/BID handlers | Confirmed in `/tmp/opencode/relic.wat` and `/tmp/opencode/relic.dcmp` (`relic.wasm` challenge binary) |
| `EV_DEFER` timer is raw `setTimeout`, not stored in `c.timers`, and takeover does not cancel the pending reveal | Confirmed in Worker source `src/worker/src/warden.js` path and in live double-RESUME behavior |
| Double `RESUME` restores card `10` while pending | Confirmed in wasm handlers and **live-validated over all 200 rounds** |
| 20-win streak/flag capture, final state and timings | Confirmed live in `relic_live_run.log` |
| 100,000-match heuristic rates | Ideal-random offline Monte Carlo (`strategy_benchmark.py`, `benchmark_100k.log`); exact LCG sanity check in `wasm_baseline_20k.log` |
| Exact visible-state MDP optimum | Recurrence implemented in `optimal_solver.cpp`; prototype **timed out after 120 s**, no numeric optimum claimed |
| PRNG seed recovery / SAT inversion | Fallback research only; fixed-seed circuit checks passed, general recovery unfinished and unnecessary for this solve |

## 2. Rules and wasm-confirmed mechanics

### Match structure and scoring

* Cards are `1..10`, represented by a 10-bit hand mask (`1023` initially for both
  player and Dealer). Each hand holds each card once per match.
* Relics are a permutation of values `1..10`; one is revealed per round over
  ten rounds. Sum of all relic values is `55`.
* At each round the player bids one card still in hand; the Dealer bids one card
  still in its hand. Higher bid takes that round's relic value in points.
  **Tie awards no points to either player.** Both played cards are removed.
* After ten rounds:
  * higher player score wins the match;
  * medium mode requires a win **and** player points `>= 45` to qualify;
  * a qualified match increments the streak by 1; otherwise the streak resets to 0;
  * reaching streak `20` in medium mode terminates the session and emits the
    medium flag.
* Medium mode is wasm mode `1`, target streak `20`, required points `45`.
  Easy/hard paths exist in the binary but are not needed here.

### Qualification equivalence and relic values

Because total relic value is `55`, if the player finishes with `s >= 45`, then
the Dealer scores at most `55 - s <= 10`, so the player necessarily wins the
match. Conversely, qualification requires `s >= 45`. Therefore:

> Medium qualification is exactly the event `final player score >= 45`.

For example, in live match 1 the revealed relic order was
`[3, 6, 7, 2, 10, 1, 5, 8, 4, 9]`. Bidding `10` every round gives points
`3+6+7+2+0+1+5+8+4+9 = 45`: the Dealer's `10` tied the relic `10` round
(no points), all other rounds were player wins, final score `45-0`, streak 1.
Match 20's relic order was `[5, 8, 10, 7, 1, 3, 4, 9, 2, 6]`; the tie was on
relic `7`, so the player scored `55 - 7 = 48` and the log shows final `48-0`.

### Relevant wasm state layout and handlers

Offsets confirmed from WAT/decompiled `relic.wasm`:

| Offset | Meaning |
|---:|---|
| `+8` | mode (`1` = medium) |
| `+12` | player hand mask |
| `+14` | Dealer hand mask |
| `+16` | saved hand at start of round |
| `+20 + 4*count` | played-card bid history array |
| `+60` | bid history count (normally cards played this round) |
| `+64` | relic order array |
| `+104` | round counter |
| `+108` | pending-round flag |
| `+112` | pending player bid |
| `+116`, `+120` | player score, Dealer score |
| `+124` | match number |
| `+128`, `+132` | current streak, target streak |
| `+136` | terminal flag |
| `+144` | 64-bit LCG PRNG state |
| `+152` | 32-hex-character session token |

Handlers relevant to the exploit:

* **`func27` (`f_ba`) — `RESUME <token>`**: validates the 32-character token,
  rotates the token, takes ownership from the old connection, copies the saved
  hand at `+16` into the live hand at `+12`, **subtracts every card in the bid
  history**, sets bid count `+60 = 0`, leaves pending flag `+108` and pending
  card `+112` intact.
* **`func29` (`f_da`) — `BID <card>`**: removes the card from the live hand,
  writes it to bid history, increments `+60`, sets pending `+108 = 1`, stores the
  pending card at `+112`, and schedules the 500 ms reveal through `EV_DEFER`.
* Worker takeover drops the old socket, but `EV_DEFER` uses raw `setTimeout`
  outside `c.timers`, so the pending reveal timer survives.

## 3. Double-RESUME vulnerability and live exploit

### Invariant manipulation

At the start of a round, saved hand `+16` contains all cards still available,
the live hand `+12` contains those cards, and bid history count `+60` is `0`.

After `BID 10`:

* live hand = saved hand minus `10`;
* bid history = `[10]`, count = `1`;
* pending = `1`, pending card = `10`;
* 500 ms timer is armed.

Now open two fresh WebSocket connections and send:

1. **First `RESUME` with the current token on connection A.**
   The handler rebuilds the live hand as `saved hand - history = saved hand - 10`,
   then sets history count to `0`. Card `10` is still missing, but the history is
   now empty and pending remains `1`.
2. Capture the rotated token from connection A's
   `RESUMED TOKEN <new_token>` response and immediately send
   **`RESUME <new_token>` on connection B.**
   The handler again rebuilds the live hand from saved hand, this time subtracting
   an **empty** history. Card `10` is restored into the live hand. Pending is
   still `1`, pending card is still `10`.

When the 500 ms timer fires, the round resolves using pending card `10` for the
player, even though the restored live hand still contains `10`. At round/match
completion the game copies the current live hand into saved hand, preserving the
restored card for the next round. Repeating this every round lets the player bid
`10` all ten rounds and in every subsequent match.

### Practical live orchestration

`relic_live_runner.py`:

* maintains a background pool of pre-opened fresh WebSockets because `RESUME` is
  only accepted on a connection that has not issued another command and because
  handshakes are latency/rate-limited;
* sends `MODE medium` once and tracks the owner connection plus its current token;
* every round sends `BID 10` on the owner, waits 25 ms so BID is processed before
  any takeover, then sends the two `RESUME`s in order on two fresh pooled sockets,
  parsing each rotated token before the next command;
* makes connection B the new owner and waits for `STATE` (or terminal `FLAG`);
* asserts card `10` is present in every next hand, Dealer score stays `0`, the
  score is at least `45` at match end, and streak increments to `20`.

Observed live timing relative to sending `BID 10` (from `relic_live_run.log`):
first `RESUMED TOKEN` usually around `0.29–0.40 s`, second around `0.56–0.76 s`,
and resolved `STATE` around `0.76–0.88 s`. The absolute offsets include network
latency, but in every round the second takeover was processed before the pending
resolution; all 200 rounds restored `10` and advanced correctly.

Final live terminal lines:

```text
[final state] match=20 round=10 score=48-0 streak=20/20 hand=1 2 3 4 5 6 7 8 9 10
[FLAG] idk{pr3d1ct4bl3_d34l3r_lcg_354000a5}
CAPTURED idk{pr3d1ct4bl3_d34l3r_lcg_354000a5}
```

## 4. Full-information oracle guarantee

Suppose a player could see the Dealer's current-round bid `d` before bidding.
The Dealer's bids are a permutation of `1..10` because each card is removed
after use.

Strategy:

* if `d < 10`, bid `d + 1`;
* if `d = 10`, bid `1`.

The cards used are `{2,...,10}` for Dealer bids `{1,...,9}` and `1` for Dealer
bid `10`; every player card is used exactly once, so the response is always
available. The player wins every round where `d <= 9` and loses only the round
where `d = 10`, scoring:

```text
player = 55 - r10 >= 45
dealer = r10 <= 10
```

Thus the oracle always qualifies, with worst case exactly `45` (Dealer's `10`
paired with relic `10`). The double-RESUME exploit attains the same player-score
outcome `55 - r10` deterministically, while forcing Dealer score `0` instead of
`r10`.

### Proving a non-uniform `r10`

Dealer choice depends on the current relic value, so Dealer's `10` is not
uniform over the ten relic positions. An exact forward DP over
(remaining Dealer mask, remaining relic mask) using the Dealer weights gives:

```text
E[r10] = 4.347394135937659
E[player score] = 55 - E[r10] = 50.65260586406234
```

| Relic `r10` | Probability | Score `55 - r10` |
|---:|---:|---:|
| 1 | 0.139008042 | 54 |
| 2 | 0.142520613 | 53 |
| 3 | 0.142492388 | 52 |
| 4 | 0.136748349 | 51 |
| 5 | 0.123799463 | 50 |
| 6 | 0.104376651 | 49 |
| 7 | 0.081775990 | 48 |
| 8 | 0.059978888 | 47 |
| 9 | 0.041642109 | 46 |
| 10 | 0.027657508 | 45 |

So the guaranteed exploit scores between `45` and `54`, averaging about `50.65`.

## 5. Dealer logic and PRNG

The medium Dealer is a fixed-weighted stochastic policy, not a strategic
adversary. For current relic `r` and Dealer remaining-card mask `D`, each
remaining card `c in D` gets weight

```text
w(c | r) = (|c - r| + 6)^2
W(r, D)  = sum_{c in D} w(c | r)
```

The Dealer samples `c` with probability `w(c | r) / W(r, D)` in ascending card
order. Examples of weights `c = 1..10`:

| Relic | Weights `w(1)..w(10)` | Total |
|---:|---|---:|
| 1 | 36, 49, 64, 81, 100, 121, 144, 169, 196, 225 | 1185 |
| 7 | 144, 121, 100, 81, 64, 49, 36, 49, 64, 81 | 789 |
| 10 | 225, 196, 169, 144, 121, 100, 81, 64, 49, 36 | 1185 |

Intuition: high relics make low Dealer cards much more likely (they are far from
`r`, so `(|c-r|+6)^2` is large); low relics favor high Dealer cards. That is why
Dealer's `10` tends to appear on low-value relics, explaining the exact `r10`
table above.

### Exact PRNG

`func17` (`f_r`) in medium mode uses a 64-bit LCG:

```text
A = 0xD1342543DE82EF95
C = 0x2C9277B5AC564B05
state <- (state * A + C) mod 2^64
u     <- (state >> 36)            # 28-bit output
```

* Relic shuffle `f_s` starts from `[1..10]` and for remaining lengths
  `10,9,...,2` draws `u` and swaps with `u % rem` (Fisher–Yates).
* Dealer selection uses `u % W(r, D)` and walks the ascending cumulative
  weights to choose the card.

The exact LCG and shuffle are implemented in `relic_sim.py` for `rng="wasm"`.
For the 100,000-match benchmark below, ideal independent uniform sampling is used
for clean policy comparison; the 28-bit modulo bias is below `W/2^28 < 5e-6`
and a 20,000-match exact-LCG sanity run in `wasm_baseline_20k.log` agrees closely
with the ideal baselines.

Because the Dealer/PRNG behavior is deterministic given a 64-bit seed, PRNG
prediction was investigated as a fallback (`xor_bits.py` and solver experiments).
Fixed-seed circuit validation passed, but full free-seed recovery was not
completed and is no longer needed: the protocol bug yields the oracle guarantee
without predicting a single Dealer draw.

## 6. Visible-state bidding analysis and advisor

At bidding time the player can know:

* current round and revealed current relic `r`;
* own remaining hand mask `P`;
* Dealer's remaining card mask `D`, inferred from previously revealed Dealer bids;
* current scores and remaining unrevealed relic set/history.

The Dealer does not observe or depend on the player's current bid, so for a
candidate card `p in P`:

```text
P(win with p) = P(Dealer c < p | D, r)
              = sum_{c in D, c < p} w(c | r) / W(r, D)

immediate EV(p) = r * P(win with p)      (ties and losses give 0 player points)
```

Because `P(win)` is nondecreasing in `p`, **myopic immediate-EV maximization
always bids the highest remaining card**. It scores the most expected points in
the current round but wastes scarce high cards on low relics and performs badly
for the 45-point qualification objective. Two match-aware scarcity heuristics:

```text
linear heuristic:  maximize  r * P(win with p) - 0.05 * p^2
rank heuristic:    maximize  r * P(win with p) - 4 * rank(p)/(m-1)
```

where `rank(p) = 0` is the lowest card in hand and `m` is hand size.

### Worked advisor examples

Run `python3 strategy_advisor.py --examples` for full tables
(`advisor_examples.log`). Summary:

| State | Immediate-EV pick (value) | Linear `lam=0.05,p^2` pick (objective) | Rank `lam=4` pick (objective) |
|---|---|---|---|
| full/full, `r=1` | `10` (0.8101) | `1` (-0.0500) | `1` (0.0000) |
| full/full, `r=7` | `10` (6.2814) | `6` (2.7247) | `6` (2.3025) |
| full/full, `r=10` | `10` (9.6962) | `7` (5.6091) | `9` (5.7271) |
| player `1..9`, Dealer `2..10`, `r=7` | `9` (5.4264) | `6` (2.1721) | `7` (1.5039) |

Example calculation for full hands, `r=7`, candidate `p=6`:

```text
W(7, full) = 789
cards below 6: weights 144+121+100+81+64 = 510
P(win with 6) = 510/789 = 0.6464
immediate EV = 7 * 510/789 = 4.5247
linear score = 4.5247 - 0.05 * 36 = 2.7247
```

For `r=1`, `p=10` wins with probability `(1185-225)/1185 = 960/1185 = 0.8101`
(EV `0.8101`), but the linear heuristic penalizes it by `0.05*100 = 5`, so it
sacrifices relic 1 with card 1 instead of burning card 10. The advisor reports
Dealer weights, `P(win)`, `P(tie)`, `P(loss)`, immediate EV, both scarcity
objectives, and the three recommended bids, using only visible state. It is a
decision aid and heuristic, not a solved match-level optimum.

## 7. Exact DP / expectimax analysis

Let `R, P, D` be masks of remaining relic values, player cards, and Dealer cards,
all with equal population count `m`; let `s` be current player score. Define
`V(R,P,D,s)` as the maximum probability under the ideal Dealer distribution of
finishing with at least 45 points from this visible state.

Boundary conditions:

```text
V = 1                                        if s >= 45
V = 0                                        if m == 0 and s < 45
V = 0                                        if s + sum(r in R) < 45
```

Otherwise the next relic is uniform over the remaining set `R`; after seeing
`r`, the player chooses `p in P`, then the Dealer randomly chooses `c in D`:

```text
V(R,P,D,s) = (1/m) * sum_{r in R} max_{p in P} sum_{c in D}
             [ w(c|r)/W(r,D) *
               V(R\{r}, P\{p}, D\{c}, s + r * 1[p > c]) ]
```

with terminal checks applied to the successor. This is an expectimax/MDP
recurrence: the only optimization is the player's `max`; the Dealer is not an
adversarial minimizer, it is a fixed weighted chance node. Tracking Dealer score
is unnecessary because qualification equals `s_final >= 45` as shown above.

`optimal_solver.cpp` implements this recurrence with a memoized hash table.
The prototype did not finish within 120 seconds. Even before score values, the
equal-popcount state count is `sum_k C(10,k)^3 = 38,165,260` triples, and
reachable score variations enlarge the key space greatly. No numerical exact-DP
optimum is claimed. The live exploit avoids this state-space issue because its
outcome is proved algebraically to have qualification probability `1`.

## 8. 100,000-match strategy benchmark

`strategy_benchmark.py 100000` runs 100,000 matches per policy using paired
Dealer/relic draws in the ideal model; results saved in `benchmark_100k.log`.
`win%` is match win rate; `qual>=45%` is qualification rate (`win and score>=45`);
`q^20` is `(qual rate)^20`, the naive probability of 20 consecutive qualifying
matches under i.i.d. qualification rate `q`.

| Policy | Win % | Qualify % | Avg player pts | Avg Dealer pts | `q^20` |
|---|---:|---:|---:|---:|---:|
| oracle (`d+1`, or `1` vs `d=10`) | 100.000 | 100.000 | 50.65 | 4.35 | 1 |
| restore-10 exploit (exact guarantee) | 100.000 | 100.000 | 50.65 | 0.00 | 1 |
| linear `lam=0.05, p^2` | 95.750 | 6.529 | 35.52 | 16.05 | `1.981e-24` |
| rank `lam=4, cp=1` | 94.894 | 6.104 | 35.20 | 16.30 | `5.156e-25` |
| save_high | 73.196 | 1.836 | 29.17 | 20.34 | `1.894e-35` |
| lowest | 71.130 | 1.095 | 28.50 | 21.02 | `6.142e-40` |
| random | 64.994 | 0.494 | 27.27 | 22.19 | `7.491e-47` |
| highest | 60.737 | 0.250 | 26.69 | 23.22 | `9.095e-53` |
| greedy immediate EV | 60.031 | 0.250 | 26.69 | 23.33 | `9.095e-53` |

95% confidence half-widths for qualification rates are at most about `0.15%`.
Confirmation from the exact-LCG simulator (`wasm_baseline_20k.log`, 20k games,
different sample size/seed) shows the same ordering: random 0.78%, lowest 0.95%,
highest 0.25%, greedy immediate 0.25%, save_high 1.69% qualification.

Key findings:

* Highest and greedy immediate EV are identical because immediate EV is monotone
  in the bid; both qualify only 0.25% of matches.
* Even policies winning >94% of matches qualify only ~6% because the 45-point
  threshold is strict. Under ordinary play, 20 consecutive qualifications via
  visible-state heuristics is astronomically unlikely (`q^20 ~ 1e-24` at best
  tested here), motivating either exact PRNG prediction or the protocol exploit.
* Oracle and double-RESUME exploit guarantee 100% qualification deterministically.

## 9. Step-by-step exploit walkthrough

1. Inspect the challenge protocol/WASM (`relic.wasm`, decompile to
   `/tmp/opencode/relic.wat` and `/tmp/opencode/relic.dcmp`), recovering the match
   rules, medium target `20`, threshold `45`, state offsets, weights, LCG, and
   `BID`/`RESUME` handlers.
2. Notice `BID` sets pending (`+108`) and schedules a 500 ms reveal, while
   `RESUME` rebuilds the hand from saved hand minus bid history and zeroes the
   history count without checking/clearing pending.
3. Connect to `wss://idkthectf-relic-duel.chals.io/ws`, send `MODE medium`, obtain
   the initial 32-hex token, round state, and full hand `1..10`.
4. Pre-open a pool of fresh additional WebSockets (three needed at start of each
   round: owner plus two takeover sockets).
5. Each round:
   * send `BID 10` on the current owner connection;
   * wait ~25 ms so BID is processed;
   * on fresh socket A send `RESUME <current_token>`;
   * read `RESUMED TOKEN <token1>` from A;
   * immediately on fresh socket B send `RESUME <token1>`;
   * read `RESUMED TOKEN <token2>` from B; make B the new owner with token2.
6. The first RESUME zeroes bid history; the second rebuilds from the
   saved hand with empty history, restoring card `10` while pending card `10`
   remains set. The pending 500 ms timer resolves the round with bid `10`.
7. Parse `STATE`: confirm card `10` is back in hand, Dealer score remains `0`,
   and advance until round 10 completes; confirm streak increments and score is
   `>= 45`.
8. Repeat for 20 matches. On match 20 round 10 the terminal response contains
   `FLAG idk{pr3d1ct4bl3_d34l3r_lcg_354000a5}`.
9. Append the flag to `flag.md` under Web and do not submit it to CTFd.

## 10. Artifacts

All under `/home/gautam/CTFs/IDK/web/96_Relic_Duel_2/`:

* `relic_live_runner.py` — working live double-RESUME exploit client.
* `relic_live_run.log` — complete 20-match live run, timings, terminal state, flag.
* `strategy_advisor.py`, `advisor_examples.log` — visible-state EV/scarcity advisor
  and worked tables.
* `strategy_benchmark.py`, `benchmark_100k.log` — 100,000-match policy benchmark
  and exact `r10` distribution DP.
* `relic_sim.py`, `wasm_baseline_20k.log` — exact rules/LCG simulator and
  wasm-RNG baseline check.
* `policy_explore.py` — fast heuristic parameter sweep.
* `optimal_solver.cpp` — exact MDP recurrence prototype (timed out after 120 s).
* `xor_bits.py` and `solve_*.py` — PRNG/SAT recovery experiments (fallback only).
