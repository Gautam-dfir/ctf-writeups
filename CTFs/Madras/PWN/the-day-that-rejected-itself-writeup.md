---
title: "The Day That Rejected Itself"
ctf: "Madras CTF"
date: 2026-12-05
category: pwn
difficulty: easy
points: unknown
flag_format: "instruction + rejecting receipts (no wrapper given)"
author: "unknown"
---

# The Day That Rejected Itself

## Summary

Four candidate histories each claim that one instruction, sent back every morning, produced a chain of states. Each history has to be replayed with the deterministic transition table and checked against the signed receipts, in receipt (causal) order. Its last day also has to reproduce itself, because the same instruction is sent again the next morning. Only `HOLD-7` passes every check.

## Solution

### Step 1: Replay each history against the transitions and receipts

For each history, do four checks:
1. The instruction has to be in the `sealed` set, or its receipts are not signed.
2. Each step `states[i] -> states[i+1]` has to equal `transition[instruction](states[i])`.
3. Each step has to equal the pair recorded in the matching receipt.
4. The final state has to be a fixed point (`f(last) == last`). The relay sends the same instruction again tomorrow, so the loop only closes if the day repeats.

The timestamps are not used anywhere. Receipt order is the causal order.

```python
#!/usr/bin/env python3
# usage: python3 -I solve_day.py <path to extracted the-day-that-rejected-itself dir>
import json, sys, os
base = sys.argv[1]
H = json.load(open(os.path.join(base, "histories.json")))["histories"]
R = json.load(open(os.path.join(base, "rules.json")))
T, rc = R["transitions"], dict(R["receipts"])
sealed = set(rc.pop("sealed"))

survivors = []
for h in H:
    ins, st, why = h["instruction"], h["states"], None
    if ins not in sealed:                                  # receipts for an unsealed instruction are not signed
        why = f"{h['receipts'][0]}: {ins} is not in the sealed set"
    for i, rid in enumerate(h["receipts"]):                # receipt order = causal order
        if why: break
        before, claimed = st[i], st[i + 1]
        expect = T[ins].get(before)                        # deterministic recomputation
        if rc[rid] != [before, claimed] or expect != claimed:
            why = f"{rid}: records {rc[rid][0]}->{rc[rid][1]} but {ins}({before}) = {expect}"
    if not why:                                            # self-consistency: tomorrow's replay must reproduce today
        last = st[-1]
        if T[ins].get(last) != last:
            why = (f"{h['receipts'][-1]}: ends at {last}, but {ins}({last}) = "
                   f"{T[ins].get(last)}; no receipt {last}->{last} closes the loop")
    print(f"{h['id']} {ins:8} {'VALID' if not why else 'REJECTED by ' + why}")
    if not why: survivors.append(ins)

assert len(set(survivors)) == 1
print("Surviving instruction:", survivors[0])
```

Output:

```text
H-A HOLD-7   VALID
H-B HOLD-7   REJECTED by R1: records S0->S2 but HOLD-7(S0) = S1
H-C SEND-3   REJECTED by R6: ends at S4, but SEND-3(S4) = None; no receipt S4->S4 closes the loop
H-D ERASE-2  REJECTED by R7: ERASE-2 is not in the sealed set
Surviving instruction: HOLD-7
```

### Step 2: One rejecting receipt per alternative

| History | Instruction | Rejecting receipt | Why |
|---|---|---|---|
| H-A | HOLD-7 | none (R2, R4 both agree) | S0→S1→S1 matches the rules, and R4 = S1→S1 closes the loop |
| H-B | HOLD-7 | **R1** (S0→S2) | HOLD-7 is deterministic: S0→S1, never S2. The history only fits its timestamps |
| H-C | SEND-3 | **R6** (S3→S4) | The chain ends at S4. SEND-3 has no transition from S4 and no receipt S4→S4 exists, so the next morning's replay cannot reproduce the day |
| H-D | ERASE-2 | **R7** (S0→S9) | ERASE-2 is not in `sealed`, so its receipts R7/R8 are not signed evidence |

Note: H-C passes the literal per-step checks (R5 and R6 both match). It fails only on the self-consistency condition, which comes from "one instruction backward *each morning*" and "survives every self-consistent history". H-A, H-B and H-D each end with a self-loop receipt (R4, R3, R8); H-C is the only one that doesn't.

## Flag

```text
HOLD-7  (rejecting receipts: SEND-3 -> R6, ERASE-2 -> R7, H-B's HOLD-7 history -> R1)
```
