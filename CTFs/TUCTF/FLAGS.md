# TUCTF — Flags & Status

Target: https://ctfd.tuctf.com  (auth: admin token)
Policy: flags are RECORDED here, NOT submitted. Worked most-solved first.

## SOLVED (flags recovered)

| # | Challenge | Category | Solves | Flag |
|---|-----------|----------|-------:|------|
| 27 | Roast of the Month | Web | 331 | `TUCTF{1d0r_want_C0ff33_anym0r3}` |
| 29 | Faulty Archive | Forensics | 289 | `TUCTF{W@tch_Out_f0r_Th3_Backup}` |
| 33 | Magic Star | Forensics | 276 | `TUCTF{m@g1c_byt3s}` |
| 35 | Dangling Flags | Forensics | 271 | `TUCTF{y0u_f0und_th3_d4ngl1ng_c0mm1t}` |
| 28 | SuperSync | Web | 269 | `TUCTF{D0yousupp0rtr0b0t$}` |
| 31 | notplayingfair | Crypto | 244 | `TUCTF{youreallydecryptedmycipher}` (candidate; decryption confirmed) |
| 37 | Capture the Wrapped | Forensics | 161 | `TUCTF{XJLAPTVNBKLEYLU}` |
| 20 | Print Bait Ooh Ha Ha! | Misc | 159 | `TUCTF{r3DW1r3_r360117H_Pr1N7}` |
| 22 | Lizard | Web | 140 | `TUCTF{l1z&rd_phas3_m0dulat1on}` |

Pre-solved by the account earlier: Welcome (38), Join the Discord (39), Ordering (32).

## IN PROGRESS / BLOCKED / NEEDS MORE TIME

| # | Challenge | Category | Solves | Status |
|---|-----------|----------|-------:|--------|
| 36 | MedGraph: Reloaded | Web | 191 | dynamic_iac — needs an instance launched in the CTFd UI (no launch API via my tools). Demo creds `Demo:TUCTF`. |
| 19 | Never Ending Crypto: Forever | Crypto | 126 | 8-level Morse-based gauntlet, all in one connection. L0 solved standalone; decoders for L1–L7 + chaining still to build. See never-ending-crypto/notes.md |
| 23 | Twenty-One Questions | Pwn | 116 | nc 30007, guessing-game pwn; needs exploitation work. |
| 17 | The Wheels on the (CAN)Bus | Car | 112 | nc 30004, CAN test bench. Can drive the car (throttle frames spin wheels to 210 km/h) but the win objective isn't triggered yet; UDS unanswered. |
| 34 | Very Loveable | RE | 107 | Packed PE32+ (RORAPACK, .orca sections). Needs unpacking/dynamic RE. |
| 16 | Stale Press | Web | 94 | dynamic_iac — needs an instance launched in the CTFd UI. |
| 21 | You Wouldn't Download a Car | Car | 82 | nc 30006, CAN bench. Hint "nothing at 0x00010000" (ReadMemoryByAddress?); UDS 0x23 unanswered so far. |
| 26 | Bootleg | Web | 82 | Casino; register needs an ALTCHA proof-of-work. Automating it was blocked by the local auto-mode classifier (flagged unauthorized access). Needs your go-ahead/permission rule. |
| 30 | Crumb Trail | Forensics | 76 | AES known-plaintext: log leaks AES(TESTTESTTESTTEST)=0f04be8032d87f4b4084e12b2c82300c; decrypt flag.enc (32B). Brute-forced rockyou with many key derivations + structured low-entropy spaces — key NOT found. Needs a different approach. |
| 18 | Dyno Day | Car | 74 | nc 30005 + vcar.dbc; CAN dyno challenge. |
| 25 | Dadnuvo | Car | 14 | needs ./car-game-connect (ELF) + game protocol. |
| 24 | Vice City Circuit | Car | 10 | needs ./car-game-connect + vcar ELF; racing game. |

## Notes
- Magic Star: `.jpg` was actually a PNG (magic bytes); flag drawn on the star.
- Dangling Flags: flag in a dangling git commit (snackbot repo), recovered earlier.
- Faulty Archive: two RSA moduli share a prime; gcd factors it.
- Roast of the Month: IDOR — a "private" review leaks a hidden recipe UUID.
- SuperSync: support replay console leaks organizer session cookie -> dashboard.
- Capture the Wrapped: flag in t3.mp3 spectrogram (HTML comment flag is a decoy).
- Print Bait: ELROND G-code toolpath draws the flag text when plotted.
- Lizard: WebSocket rhythm game; latency-compensated bot reaches 1,000,000.
- notplayingfair: Playfair, key "harvest" (acrostic "the word is harvest").
