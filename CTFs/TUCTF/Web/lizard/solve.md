# Lizard (Web, 140 solves)  —  TUCTF{l1z&rd_phas3_m0dulat1on}

Target: https://lizard.tuctf.com  (a rhythm game "Lizard Dance Revolution")
Score to win: 1,000,000. Flag is returned by the server on win.

Protocol: WebSocket at wss://lizard.tuctf.com/ws
  client -> {"type":"startGame"}
  server -> gameUpdate with state.lizards[] = [{id, lane, position, speed, active}]
            position rises ~1.32/s; hit zone is near position ~1.0
  client -> {"type":"keyPress","lane":L,"time":...}
  server -> {"type":"hit", score:+100*combo (x multiplier at high combo)} or
            {"type":"miss"} (combo reset). Score only ever increases.

Key facts (reverse-engineered by probing):
- Server validates position server-side; client "time" field is ignored.
- A press lands as a HIT only if the lizard is in the window when it ARRIVES.
- RTT ~300ms, window ~110ms, so you must press EARLY. Calibration of
  received-position bands showed pressing when received position is in
  [0.62, 0.70] yields ~100% hits (latency carries it into the window).

Solver: one WebSocket; press each lizard exactly once when its received
position is in [0.63, 0.71]; never double-press (out-of-window press = miss).
Combo climbs, the multiplier kicks in, cumulative score reaches 1,000,000.
~13 minutes in a single continuous session (score is per-session).

Win message: "CONGRATULATIONS! You reached 1006950 points!"
Flag: TUCTF{l1z&rd_phas3_m0dulat1on}

(solver script: scratchpad liz_final.py)
