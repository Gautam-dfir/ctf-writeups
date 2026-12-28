#!/usr/bin/env python3
"""Test dealer constraint encodings in Boolector."""
import sys,time,argparse,random
sys.path.insert(0,'.')
from relic_sim import *
from solve_rng import make_obs
from solve_rng3 import coefficients

def solve(obs, dealer_enc='quot', engine=None, sat_engine=None):
    import pyboolector as pb
    b=pb.Boolector(); b.Set_opt(pb.BtorOption.BTOR_OPT_MODEL_GEN,1)
    if engine is not None: b.Set_opt(pb.BtorOption.BTOR_OPT_ENGINE,engine)
    if sat_engine is not None: b.Set_opt(pb.BtorOption.BTOR_OPT_SAT_ENGINE,sat_engine)
    s0=b.Var(b.BitVecSort(64),'s0')
    aks,bks=coefficients(len(obs))
    def rem_auto(x, mod):
        s12=b.BitVecSort(12); r=b.Const(0,12); M=b.Const(mod,12)
        for i in range(27,-1,-1):
            t=b.Add(b.Sll(r,b.Const(1,12)),b.Uext(b.Slice(x,i,i),11))
            r=b.Cond(b.Ugte(t,M),b.Sub(t,M),t)
        return r
    for k,ob in enumerate(obs):
        st=b.Add(b.Mul(s0,b.Const(aks[k],64)),b.Const(bks[k],64))
        x=b.Slice(st,63,36)
        if ob[0]=='shuffle':
            _,j,rem=ob
            b.Assert(b.Eq(b.Urem(x,b.Const(rem,28)),b.Const(j,28)))
        else:
            _,r,D,ch=ob; w=dealer_weights(D,r); S=sum(v for _,v in w)
            lo=sum(v for c,v in w if c<ch); hi=lo+sum(v for c,v in w if c==ch); W=hi-lo
            if dealer_enc=='quot':
                # width 40: q 25b, r 12b, x 40
                qwidth=25; w40=40
                q=b.Var(b.BitVecSort(qwidth),f'q{k}')
                rr=b.Var(b.BitVecSort(12),f'm{k}')
                maxq=(2**28-1-lo)//S
                b.Assert(b.Ulte(q,b.Const(maxq,qwidth)))
                x40=b.Uext(x,12)
                q40=b.Uext(q,15)
                r40=b.Uext(rr,28)
                b.Assert(b.Eq(x40,b.Add(b.Mul(q40,b.Const(S,40)),r40)))
                b.Assert(b.Ugte(rr,b.Const(lo,12)))
                b.Assert(b.Ult(rr,b.Const(hi,12)))
            elif dealer_enc=='disj':
                ra=rem_auto(x,S)
                # OR of equalities
                terms=[b.Eq(ra,b.Const(c,12)) for c in range(lo,hi)]
                e=terms[0]
                for t in terms[1:]: e=b.Or(e,t)
                b.Assert(e)
            elif dealer_enc=='auto':
                ra=rem_auto(x,S)
                b.Assert(b.Ugte(ra,b.Const(lo,12))); b.Assert(b.Ult(ra,b.Const(hi,12)))
            elif dealer_enc=='urem':
                u=b.Urem(x,b.Const(S,28))
                b.Assert(b.Ugte(u,b.Const(lo,28))); b.Assert(b.Ult(u,b.Const(hi,28)))
            elif dealer_enc=='auto_sub':
                # (x + S-lo) mod S < W? use automaton on x+const
                ra=rem_auto(x,S)
                # compute ((ra - lo) mod S) via conditional
                diff=b.Cond(b.Ugte(ra,b.Const(lo,12)),b.Sub(ra,b.Const(lo,12)),b.Add(ra,b.Const(S-lo,12)))
                b.Assert(b.Ult(diff,b.Const(W,12)))
    t=time.time(); res=b.Sat(); dt=time.time()-t
    sol=int(s0.assignment,2) if res==b.SAT else None
    return res,dt,sol

if __name__=='__main__':
    ap=argparse.ArgumentParser(); ap.add_argument('--matches',type=int,default=1); ap.add_argument('--enc',default='quot'); ap.add_argument('--seed',type=lambda x:int(x,0),default=None); ap.add_argument('--prefix',type=int,default=0); ap.add_argument('--engine',type=int,default=None); ap.add_argument('--sat-engine',type=int,default=None)
    args=ap.parse_args(); seed=args.seed if args.seed is not None else random.getrandbits(64)
    obs=make_obs(args.matches,seed)
    if args.prefix: obs=obs[:args.prefix]
    print(f'seed={seed:#x} m={args.matches} obs={len(obs)} enc={args.enc}',flush=True)
    res,dt,sol=solve(obs,args.enc,args.engine,args.sat_engine)
    print('res',res,'dt',round(dt,3),'sol',hex(sol) if sol is not None else None,'match',sol==seed if sol is not None else None,flush=True)
