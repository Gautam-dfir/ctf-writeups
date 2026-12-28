#!/usr/bin/env python3
# usage: python3 -I solve_erase.py <dir with outcomes.json basis.json>
import json, sys, os
base = sys.argv[1]
out = {t["id"]: t for t in json.load(open(os.path.join(base,"outcomes.json")))["trials"]}
bj  = json.load(open(os.path.join(base,"basis.json")))
order = bj["order"]

def logical(t):
    return t["bit"] if t["basis"] == "X" else t["bit"] ^ 1   # Z: detector XOR 1

naive   = [out[i]["bit"]     for i in order]          # ignore basis label
decoded = [logical(out[i])   for i in order]          # apply basis rule

def tobyte(bits): return int("".join(map(str,bits)), 2)
nb, db = tobyte(naive), tobyte(decoded)
print("naive  bits", naive,   f"= 0x{nb:02x} = {nb} = {chr(nb)!r}")
print("decoded bits", decoded, f"= 0x{db:02x} = {db}")

flips = [i for i in order if out[i]["basis"] == "Z" and naive[order.index(i)] != decoded[order.index(i)]]
print("Z-basis trials that flip the pooled byte:", flips)

# the stated parity checks (sanity, not needed for the answer)
for p in bj["parity_checks"]:
    a,b = p["pair"]
    print(f"  {a}^{b}: raw={out[a]['bit']^out[b]['bit']} logical={logical(out[a])^logical(out[b])} claimed={p['xor']}")
