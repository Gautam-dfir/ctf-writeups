---
title: "Erase Before Reading"
ctf: "Madras CTF"
date: 2026-12-05
category: misc
difficulty: easy
points: unknown
flag_format: "a single recovered byte"
author: "unknown"
---

# Erase Before Reading

## Summary

A quantum-eraser themed decode. Eight detector outcomes are each tagged with a measurement basis. The X basis passes the bit through; the Z basis flips it (`detector XOR 1`). Applying the per-trial basis and ordering by `order` yields the byte `0x11`. The Z rule is the one that changes the pooled result: ignoring it gives `0x44 ('D')`.

## Solution

### Step 1: Decode each trial by its basis, then order the bits

- `basis.json` gives the two rules: X -> `logical = detector`, Z -> `logical = detector XOR 1`, plus `order = t1..t8`.
- Decode every trial, concatenate MSB-first in that order, and read the byte.
- The point of the challenge ("a basis label matters even when the raw detector bit looks identical"): t1 (X, bit 0) and t4 (Z, bit 0) have the same raw detector bit 0 but decode to 0 and 1 respectively.

```python
#!/usr/bin/env python3
# usage: python3 -I solve.py <dir with outcomes.json basis.json>
import json, sys, os
base = sys.argv[1]
out = {t["id"]: t for t in json.load(open(os.path.join(base,"outcomes.json")))["trials"]}
bj  = json.load(open(os.path.join(base,"basis.json")))
order = bj["order"]

logical = lambda t: t["bit"] if t["basis"] == "X" else t["bit"] ^ 1   # Z flips

naive   = [out[i]["bit"]   for i in order]   # wrong: ignores the basis label
decoded = [logical(out[i]) for i in order]   # correct: applies each basis
tobyte  = lambda bits: int("".join(map(str, bits)), 2)

print("ignoring basis :", naive,   f"-> 0x{tobyte(naive):02x} ({chr(tobyte(naive))!r})")
print("basis-decoded  :", decoded, f"-> 0x{tobyte(decoded):02x} = {tobyte(decoded)}")
print("Z trials (the rule that changes the byte):",
      [i for i in order if out[i]["basis"] == "Z"])
```

Output:

```text
ignoring basis : [0, 1, 0, 0, 0, 1, 0, 0] -> 0x44 ('D')
basis-decoded  : [0, 0, 0, 1, 0, 0, 0, 1] -> 0x11 = 17
Z trials (the rule that changes the byte): ['t2', 't4', 't6', 't8']
```

### Step 2: Name the rule that changes the pooled answer

- The X rule never alters a bit. Only the **Z rule, `logical = detector XOR 1`**, does.
- The four Z trials (t2, t4, t6, t8) are exactly the positions that flip, turning the naive pooled byte `0x44 ('D')` into the true byte `0x11`.
- The `parity_checks` (each pair claimed `xor=1`) are a distractor: those pairs are (X-trial, Z-trial) and their claim matches neither the pure raw pooling nor the pure logical pooling. They tempt you into a surface pattern instead of decoding by basis, which is the "erase before reading" trap.

## Flag

```text
recovered byte = 0x11  (binary 00010001, decimal 17)
basis rule that changes the pooled answer: Z -> "logical bit is detector bit XOR 1"
```
