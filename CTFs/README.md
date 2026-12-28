# CTF workspace and agent pipeline

Each event has its own folder, with category folders inside and a `FLAGS.md` tracker.
`ctfp`, the multi-agent solver, lives in `~/tools/ctf-pipeline`.

## How the pipeline works

    triage -> up to 2 specialists at once -> flag re-checked in a clean container -> writeup
                 ^---------- reviewer re-plans <---------- if nobody solved it (max 3 rounds)

Every agent runs in the `ctf-sandbox` Docker image, without access to the home folder.
Flags are never submitted automatically.

## Use it

```bash
cd ~/tools/ctf-pipeline
./ctfp status                  # accounts and who does what
./ctfp login grok2             # sign in one account
./ctfp solve ~/CTFs/Event/Web/chall --desc "description" \
    --url http://target --remote host:port --category web \
    --flag-format 'flag\{.+?\}' --hint "optional hint"
```

Only the folder and a description are really needed. Put just the original challenge
files in the folder: agents can read everything in it, including old notes and exploits.

Results go to `<challenge>/.ctfp/run-*/`: `report.json`, `writeup/writeup.md`, and each
agent's files and logs.

| Exit code | Meaning |
|---|---|
| 0 | flag confirmed by a clean re-run |
| 2 | possible flag, check it yourself |
| 1 | not solved |

## Change it

| What | Where (in `~/tools/ctf-pipeline`) |
|---|---|
| Accounts, models, roles, time limits | `config.toml` |
| Agent instructions | `roles/*.md` |
| Tools in the sandbox | `sandbox/Dockerfile`, then `sandbox/build.sh` |
| Tests | `python3 tests/test_ctfp.py`, `sandbox/test-tools.sh` |

`profiles/` holds account logins. Never share or commit it.

## First real run: ChainVote (BackdoorCTF 2026, crypto), 23 Dec 2026

Solved in 38 minutes, in one round, against a local copy of the server with a test flag.
`getRandom()` was not in the download, so it was rebuilt from the earlier solve.

- Gemini's safety filter blocked `agy1` in both triage and solving.
- `opencode1` did all the work; its solving step took 29 of the 30 minutes allowed.
- Files: `Backdoor/Crypto/chainvote_ctfp/.ctfp/run-20261223-151730/`

## To do

- [ ] Log in `grok2` and `grok1`, so a Gemini block does not leave only OpenCode
- [ ] Put Grok before agy for crypto and pwn in `config.toml`
- [ ] Raise the `solve` time limit from 30 to 45 minutes for hard challenges
- [ ] Still untested: Grok, two specialists at once, and the reviewer on a real challenge
