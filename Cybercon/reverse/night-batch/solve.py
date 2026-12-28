import re
from z3 import *
lines=open('cons.txt').read().strip().split('\n')
d={i:BitVec(f'd{i}',16) for i in range(0,18)}
s=Solver()
for v in d.values(): s.add(ULE(v,9))
for L in lines:
    lhs,rhs=L.split(' == ')
    m=re.match(r'\((.*)\)%(\d+)$',lhs)
    e=re.sub(r'd(\d+)',lambda x:f'd[{x.group(1)}]',m.group(1))
    s.add(URem(eval(e),int(m.group(2)))==int(rhs))
sols=[]
while s.check()==sat and len(sols)<10:
    m=s.model(); k=''.join(str(m[d[i]].as_long()) for i in range(0,18)); sols.append(k)
    s.add(Or([d[i]!=m[d[i]] for i in range(0,18)]))
print(sols)
