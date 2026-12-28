---
title: "Salt Ledger"
ctf: "Madras CTF"
date: 2026-12-05
category: crypto
difficulty: easy
points: unknown
flag_format: "BOOT0{...}"
author: "unknown"
---

# Salt Ledger

## Summary

A 4-leaf SHA-256 Merkle tree commits to exact record bytes, but the published ledger shows position 2 in a reformatted way (`C | 4 | 19`). Rebuilding the canonical serialization (zero-padded fields, no spaces) and checking every candidate against the published root shows that only `C|04|0019` was committed.

## Solution

### Step 1: Rebuild the committed leaf and verify the inclusion proof

- `serialization.md` says a record is `letter|count|value`, where the value is a **four-digit zero-padded** number, and that the exact bytes, leading zeroes included, are what gets hashed. Leaf = `SHA256("leaf\0" + bytes)`, node = `SHA256("node\0" + L + R)`, and at each level an even index goes on the left.
- Position 2 is even, so the leaf goes on the left of sibling 0 (the leaf at position 3). Their parent has index 1, which is odd, so it goes on the right of sibling 1 (the node over positions 0 and 1).
- Both siblings can be rebuilt from the other three disclosed records, so the proof is fully determined by public data.
- Out of the four spellings in `candidates.txt`, only `C|04|0019` hashes up to the published root. The displayed form `C|4|19`, which the reviewer suggests in `case-notes.txt`, gives a different leaf digest and is rejected.

```python
#!/usr/bin/env python3
# usage: python3 -I solve.py <path to extracted salt-ledger dir>
import hashlib, json, sys, os

base = sys.argv[1]
d = json.load(open(os.path.join(base, "disclosures.json")))
cands = open(os.path.join(base, "candidates.txt")).read().split()

leaf = lambda r: hashlib.sha256(b"leaf\0" + r.encode()).digest()
node = lambda a, b: hashlib.sha256(b"node\0" + a + b).digest()

D = d["disclosures"]
sib0, sib1 = (bytes.fromhex(h) for h in d["proof_siblings_position_2"])

# The published siblings must match what the disclosed leaves produce
assert sib0 == leaf(D["3"])                      # right neighbour of pos 2
assert sib1 == node(leaf(D["0"]), leaf(D["1"]))  # left subtree (pos 0,1)

for c in cands:
    root = node(sib1, node(leaf(c), sib0)).hex()  # pos2 left, parent right
    ok = root == d["root"]
    print(f"{c:10} -> {'ROOT MATCH' if ok else 'rejected'}")
    if ok:
        print("BOOT0{" + c.replace("|", "_") + "}")
```

Output:

```text
C|04|0019  -> ROOT MATCH
BOOT0{C_04_0019}
C|4|0019   -> rejected
C|04|19    -> rejected
C|4|19     -> rejected
```

### Step 2: Confirm with the provided checker

```bash
python3 check.py 'C|04|0019' \
  9bbcf2a1eb0fa9f7b75916f31e44a263ecfca760efe320434f6ec57319cec5e7 \
  25d53170b04bb26202d5c6db5db64937529d05ae7ce6e260cce48e03a0690c95
# BOOT0{C_04_0019}

python3 check.py 'C|4|19' 9bbc...c5e7 25d5...0c95
# proof rejected
```

The lesson: a Merkle root commits to bytes, not to what a record "means". The display layer dropped the zero padding and added spaces, so the displayed row cannot be proven against the root. Only the canonical serialization can.

## Flag

```text
BOOT0{C_04_0019}
```
