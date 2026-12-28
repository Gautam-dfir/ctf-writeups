import sys
sys.path.insert(0,'/home/gautam/nitectf/monolith')
from ana import *
from fpylll import IntegerMatrix, LLL, BKZ

def solve(samples):
    # samples: list of (i, n): s_{i+1} mod 16 = n  (s_0 = seed^salt)
    A=1; Cc=0  # s_k = A*s0 + Cc
    As={0:(1,0)}
    a,c=1,0
    for k in range(1,max(i for i,_ in samples)+2):
        a=(M*a)%p; c=(M*c+C)%p
        As[k]=(a,c)
    inv16=pow(16,-1,p)
    T=[];U=[]
    for i,n in samples:
        a,c=As[i+1]
        T.append(inv16*a%p); U.append(inv16*(c-n)%p)
    m=len(samples)
    t0inv=pow(T[0],-1,p)
    half=p//32
    aj=[];bj=[]
    for j in range(1,m):
        a_=T[j]*t0inv%p
        b_=(U[j]-a_*U[0])%p
        aj.append(a_); bj.append((b_+a_*half-half)%p)
    d=m-1
    B=half
    # lattice dim d+2
    Mx=IntegerMatrix(d+2,d+2)
    for j in range(d): Mx[j,j]=p
    for j in range(d): Mx[d,j]=aj[j]
    Mx[d,d]=1
    for j in range(d): Mx[d+1,j]=bj[j]
    Mx[d+1,d+1]=B
    LLL.reduction(Mx)
    BKZ.reduction(Mx,BKZ.Param(block_size=20))
    for r in range(d+2):
        row=[Mx[r,k] for k in range(d+2)]
        if abs(row[d+1])==B:
            sgn=1 if row[d+1]==B else -1
            y0=sgn*row[d]+half
            s0=(t0inv*(y0-U[0]))%p  # y0 = T0 s0 + U0 mod p
            # verify
            ok=all(((As[i+1][0]*s0+As[i+1][1])%p)&15==n for i,n in samples)
            if ok: return s0
    return None

if __name__=='__main__':
    if sys.argv[1]=='test':
        seed=int(sys.argv[2])
        P='/tmp/claude-1000/s/897885573077/scratchpad/'
        f=P+'s%d.wrld'%seed if seed>1 else P+'o.wrld'
        u,vox=load(f); r=decode(vox)
        samples=[(i,ds[0]|((L-5)<<2)) for i,(ds,L) in r.items()]
        s0=solve(samples)
        print(len(samples), s0 is not None and '%032x'%(s0^SALT), '%032x'%seed)
    else:
        u,vox=load(sys.argv[1]); r=decode(vox)
        samples=[(i,ds[0]|((L-5)<<2)) for i,(ds,L) in r.items()]
        s0=solve(samples)
        print(len(samples), s0 is not None and 'nite{%032x}'%(s0^SALT))
