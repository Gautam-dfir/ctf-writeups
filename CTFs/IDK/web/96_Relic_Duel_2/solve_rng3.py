#!/usr/bin/env python3
"""Closed-form direct LCG expressions for Boolector PRNG recovery."""
from __future__ import annotations
import random,sys,time,argparse
sys.path.insert(0,'.')
from relic_sim import *
from test_rng_recovery import A,C
from solve_rng import make_obs

def coefficients(n):
    A64=(1<<64)-1
    ak=[]; bk=[]
    ap=1; bp=0
    for k in range(1,n+1):
        ap=(ap*A)&A64
        bp=(bp*A+C)&A64
        ak.append(ap); bk.append(bp)
    return ak,bk

def solve_boo(obs, mode='auto', engine=None, sat_engine=None):
    import pyboolector as pb
    b=pb.Boolector(); b.Set_opt(pb.BtorOption.BTOR_OPT_MODEL_GEN,1)
    if engine is not None: b.Set_opt(pb.BtorOption.BTOR_OPT_ENGINE,engine)
    if sat_engine is not None: b.Set_opt(pb.BtorOption.BTOR_OPT_SAT_ENGINE,sat_engine)
    s64=b.BitVecSort(64); s12=b.BitVecSort(12)
    s0=b.Var(s64,'s0')
    aks,bks=coefficients(len(obs))
    def rem_auto(x, mod):
        r=b.Const(0,12); M=b.Const(mod,12)
        for i in range(27,-1,-1):
            bit=b.Slice(x,i,i)
            t=b.Add(b.Sll(r,b.Const(1,12)), b.Uext(bit,11))
            ge=b.Ugte(t,M)
            r=b.Cond(ge,b.Sub(t,M),t)
        return r
    for k,ob in enumerate(obs):
        st=b.Add(b.Mul(s0,b.Const(aks[k],64)),b.Const(bks[k],64))
        x=b.Slice(st,63,36)
        md=mode if mode!='auto' else ('urem' if (ob[0]=='shuffle' and ob[2] in (10,9,7,6,5,3)) or ob[0]=='dealer' else 'auto2')
        # auto use urem for small; automaton for dealer; test
        if ob[0]=='shuffle':
            _,j,rem=ob
            if md=='urem':
                b.Assert(b.Eq(b.Urem(x,b.Const(rem,28)),b.Const(j,28)))
            else:
                rr=rem_auto(x,rem); b.Assert(b.Eq(rr,b.Const(j,12)))
        else:
            _,r,D,ch=ob
            w=dealer_weights(D,r); S=sum(v for _,v in w)
            lo=sum(v for c,v in w if c<ch); hi=lo+sum(v for c,v in w if c==ch)
            if md=='urem':
                remx=b.Urem(x,b.Const(S,28))
                b.Assert(b.Ugte(remx,b.Const(lo,28))); b.Assert(b.Ult(remx,b.Const(hi,28)))
            else:
                rr=rem_auto(x,S)
                b.Assert(b.Ugte(rr,b.Const(lo,12))); b.Assert(b.Ult(rr,b.Const(hi,12)))
    t=time.time(); res=b.Sat(); dt=time.time()-t
    sol=int(s0.assignment,2) if res==b.SAT else None
    return res,dt,sol

if __name__=='__main__':
    ap=argparse.ArgumentParser(); ap.add_argument('--matches',type=int,default=1); ap.add_argument('--mode',default='auto'); ap.add_argument('--seed',type=lambda x:int(x,0),default=None); ap.add_argument('--prefix',type=int,default=0); ap.add_argument('--engine',type=int,default=None); ap.add_argument('--sat-engine',type=int,default=None)
    args=ap.parse_args(); seed=args.seed if args.seed is not None else random.getrandbits(64)
    obs=make_obs(args.matches,seed)
    if args.prefix: obs=obs[:args.prefix]
    print(f'seed={seed:#x} m={args.matches} obs={len(obs)} mode={args.mode} eng={args.engine} sat={args.sat_engine}',flush=True)
    res,dt,sol=solve_boo(obs,args.mode,args.engine,args.sat_engine)
    print('res',res,'dt',round(dt,3),'sol',hex(sol) if sol is not None else None,'match',sol==seed if sol is not None else None,flush=True)
