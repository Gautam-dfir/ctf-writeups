# Reindeer (SOLVED) flag: nite{a73de9530db585}
keys[1..7] = a7 3d e9 53 0d b5 85
- Leak: sample 4 = HW(p); sample 6-8 = bits of mixed=p*key (bit-model regression picks key; runner-up is 256-key).
- Group split (table vs spare via r>>31) from loop-segment GMM labels; B group = table (0x3f8), A = spare.
- Per-group channel clusters: EM over loop segments (em.py), keys per cluster via rank.py.
- Channel identity: sample 10 = HW(layout+8c) (negative coeff, like HW(p)); 7-cycle keys[c] (table) / keys[c+3] (spare)
  constraint + structured fit A[o]+B[layout[c][o]] (fixperm.py) chose B order 167,61,233,83,13,181,133.
- Wrong tries: e9a73d85b50d53, e93da785b50d53, 3da785b50d53e9, a73d85b50d53e9.
