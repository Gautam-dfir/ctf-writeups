# Never Ending Crypto: Forever (Crypto, 126)  — IN PROGRESS
nc chal.tuctf.com 30002 ; 8 levels, ALL must be solved in ONE connection (state
resets per connect); flag only after level 7. Each level: you send one text and
it shows "<text> encrypted is <morse>" (one free example), then gives repeated
"Decrypt <...>" rounds (~26) you must answer correctly.

Observed (output is always Morse of some per-level letter transform):
- L0 Starting Zone: plain Morse. SOLVED standalone (Morse decode, ~26 rounds).
- L2 Turned Around: Morse of a PERMUTED word (HELLOWORLD -> HLODEORLWL). transposition.
- L3 Picking a Profession: HELLOWORLD -> COGGKWKPGL (substitution/rot per-letter? cipher).
- L4 First Dungeon: HELLOWORLD -> UYBQRBEYJY.
- L5 New Horizons: HELLOWORLD -> ZOJMCWHJVB.
- L1 Early Game: connection flaky during probe; TBD.
- L6 Coming Together / L7 Build Online: build on previous levels.

TODO: build 8 decoders + chain in one robust session to retrieve the flag.
