---
title: "Approved Yesterday"
ctf: "Madras CTF"
date: 2026-12-05
category: pwn
difficulty: easy
points: unknown
flag_format: "BOOT0{ID}"
author: "unknown"
---

# Approved Yesterday

## Summary

This is an access-review puzzle about effective time versus ingestion time. Bob's delegation was revoked **effective 10:00**, but the system only **ingested** the change at 10:20. The evaluator applies changes by effective time, so Bob's 10:10 approval (A-101) is the first one without authority.

## Solution

### Step 1: Evaluate each request under the stated evaluator rule

From `policy.md`:
- Take the reviewer membership from the snapshot the request names (S1 = Alice, Bob; S2 = Cara).
- Apply every signed change whose **effective** time is at or before the request time, even if it was ingested later.
- Picking a snapshot does not freeze a delegation that has since been revoked.

`decoy.md` suggests flagging A-100. That is wrong: A-100 was approved at 09:30, before the revocation took effect.

```python
#!/usr/bin/env python3
# usage: python3 -I solve_approved.py <path to extracted approved-yesterday dir>
import csv, sys, os
base = sys.argv[1]
t = lambda s: int(s[:2]) * 60 + int(s[3:])
# From policy.md: baseline membership per snapshot and signed changes
reviewers = {"S1": {"Alice", "Bob"}, "S2": {"Cara"}}
# (approver, effective, ingested, change); Bob holds authority via Alice from the start of S1
changes = [("Bob", t("10:00"), t("10:20"), "revoke"),
           ("Cara", t("10:45"), t("10:46"), "grant")]
base_deleg = {"Bob"}  # Alice->Bob is active at S1 (09:00)

def valid(row):
    who, now = row["approver"], t(row["request_time"])
    if who not in reviewers[row["policy_snapshot"]]:
        return False, f"{who} is not a reviewer in {row['policy_snapshot']}"
    deleg = set(base_deleg)
    for name, eff, ing, kind in changes:
        if eff <= now:                       # effective time controls; ingestion time is ignored
            (deleg.discard if kind == "revoke" else deleg.add)(name)
    if who not in deleg:
        return False, f"{who} has no delegation in effect at {row['request_time']}"
    return True, "ok"

first = None
for row in csv.DictReader(open(os.path.join(base, "requests.csv"))):
    ok, why = valid(row)
    print(row["audit_id"], row["request_time"], row["approver"], "VALID" if ok else "INVALID: " + why)
    if not ok and first is None:
        first = row["audit_id"]
print("BOOT0{" + first + "}")
```

Output:

```text
A-100 09:30 Bob VALID
A-101 10:10 Bob INVALID: Bob has no delegation in effect at 10:10
A-102 10:30 Cara INVALID: Cara has no delegation in effect at 10:30
A-103 10:50 Bob INVALID: Bob is not a reviewer in S2
BOOT0{A-101}
```

- **A-100 (09:30):** valid. The revocation was not effective yet.
- **A-101 (10:10):** invalid. The revocation took effect at 10:00. The system didn't learn about it until 10:20, but ingestion time doesn't matter here.
- A-102 and A-103 are also invalid: Cara's delegation only takes effect at 10:45, and Bob is not in S2. They come later, so they are not the answer.

## Flag

```text
BOOT0{A-101}
```
