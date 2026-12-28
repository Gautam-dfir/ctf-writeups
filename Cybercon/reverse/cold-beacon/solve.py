import hashlib
from z3 import *
d=open('files/cold-beacon','rb').read()
T=d[0x5fa0:0x5fa0+23]; idx=d[0x5fc0:0x5fc0+138]; cnt=d[0x6050:0x6050+23]; typ=d[0x6070:0x6070+23]
k=[BitVec(f'k{i}',8) for i in range(24)]
s=Solver()
for c in k: s.add(c>=0x20,c<0x7f)
for i in range(23):
    ix=[idx[6*i+j] for j in range(cnt[i])]; t=typ[i]
    if t in (0,3,7):
        v=BitVecVal(0,8)
        for j in ix: v=v^k[j]
        s.add(v==T[i])
    elif t in (1,4):
        v=BitVecVal(0,8)
        for j in ix: v=v+k[j]
        s.add(v==T[i])
    elif t==2:
        s.add(k[ix[0]]*k[ix[1]]==T[i])
s.add(k[10]==0xa8-k[9]); s.add(k[20]==k[12]^k[4]); s.add(k[12]+k[13]==0xe3)
sols=[]
while s.check()==sat and len(sols)<200000:
    m=s.model(); b=bytes(m[c].as_long() for c in k); sols.append(b)
    s.add(Or([c!=m[c] for c in k]))
    if len(sols)>=5000: break
print(len(sols)); open("cands.txt","wb").write(b"\n".join(sols))
print(open('/dev/null').name)
