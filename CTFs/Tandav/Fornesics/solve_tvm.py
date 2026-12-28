import sys
from z3 import *
body = open(sys.argv[1], "rb").read()[4:]                 # skip 'TVM1' magic
LEN  = max((body[i+2] for i in range(0, len(body)-2, 3)
            if body[i] == 2), default=-1) + 1             # ref length = max ref index + 1
ref = [BitVec(f"r{i}", 8) for i in range(LEN)]
R   = [BitVecVal(0, 8) for _ in range(256)]
s = Solver()
for c in ref: s.add(c >= 0x20, c <= 0x7e)
rol = lambda x, n: x if n % 8 == 0 else (x << (n%8)) | LShR(x, 8-(n%8))
i = 0
while i+3 <= len(body):
    op, a, b = body[i], body[i+1], body[i+2]
    if   op == 0xff: break
    elif op == 1:  R[a] = BitVecVal(b, 8)
    elif op == 2:  R[a] = ref[b]
    elif op == 3:  R[a] = R[a] ^ b
    elif op == 4:  R[a] = R[a] + b
    elif op == 5:  R[a] = R[a] - b
    elif op == 6:  R[a] = rol(R[a], b)
    elif op == 7:  R[a] = R[a] ^ R[b]
    elif op == 8:  R[a] = R[a] * b
    elif op == 9:  s.add(R[a] == b)
    elif op == 10: R[a], R[b] = R[b], R[a]
    elif op == 11: R[a] = R[b]
    i += 3
assert s.check() == sat
m = s.model()
print("".join(chr(m[ref[i]].as_long()) for i in range(LEN)))
