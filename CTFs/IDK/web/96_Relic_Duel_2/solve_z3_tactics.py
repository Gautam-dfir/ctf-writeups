#!/usr/bin/env python3
import random,time,sys,argparse,z3
sys.path.insert(0,'.')
from relic_sim import *
from solve_rng import make_obs
from solve_rng3 import coefficients

def build_z3(obs, enc='auto', tactic=None, soft_timeout=0):
    if tactic=='qfbv-sls': s=z3.Tactic('qfbv-sls').solver()
    elif tactic=='qfbv-new-sls': s=z3.Tactic('qfbv-new-sls').solver()
    elif tactic=='qfbv-new-sls-core': s=z3.Tactic('qfbv-new-sls-core').solver()
    elif tactic=='qfbv': s=z3.Tactic('qfbv').solver()
    elif tactic=='sat': s=z3.Then('simplify','bit-blast','sat').solver()
    else: s=z3.Solver()
    if soft_timeout: s.set(timeout=soft_timeout)
    s0=z3.BitVec('s0',64)
    aks,bks=coefficients(len(obs))
    def rem_auto(x,mod):
        # z3 12-bit
        r=z3.BitVecVal(0,12); M=z3.BitVecVal(mod,12)
        for i in range(27,-1,-1):
            bit=z3.ZeroExt(11,z3.Extract(i,i,x))
            t=z3.Concat(z3.Extract(10,0,r), z3.BitVecVal(0,1)) + bit
            ge=z3.UGE(t,M)
            r=z3.If(ge,t-M,t)
        return r
    for k,ob in enumerate(obs):
        st=s0*z3.BitVecVal(aks[k],64)+z3.BitVecVal(bks[k],64)
        x=z3.Extract(63,36,st)
        if ob[0]=='shuffle':
            _,j,rem=ob
            if enc in ('urem','auto'):
                s.add(z3.URem(x,z3.BitVecVal(rem,28))==j)
            else:
                s.add(rem_auto(x,rem)==j)
        else:
            _,r,D,ch=ob; w=dealer_weights(D,r); S=sum(v for _,v in w)
            lo=sum(v for c,v in w if c<ch); hi=lo+sum(v for c,v in w if c==ch)
            if enc=='urem':
                remx=z3.URem(x,z3.BitVecVal(S,28))
                s.add(z3.UGE(remx,lo),z3.ULT(remx,hi))
            elif enc in ('auto','auto2'):
                remx=rem_auto(x,S)
                s.add(z3.UGE(remx,lo),z3.ULT(remx,hi))
            elif enc=='quot':
                q=z3.BitVec(f'q{k}',25); rr=z3.BitVec(f'r{k}',12)
                maxq=(2**28-1-lo)//S
                s.add(z3.ULE(q,maxq))
                s.add(z3.ZeroExt(12,x)==z3.ZeroExt(15,q)*z3.BitVecVal(S,40)+z3.ZeroExt(28,rr))
                s.add(z3.UGE(rr,lo),z3.ULT(rr,hi))
    return s

if __name__=='__main__':
    ap=argparse.ArgumentParser(); ap.add_argument('--matches',type=int,default=1); ap.add_argument('--enc',default='auto'); ap.add_argument('--tactic',default='qfbv-sls'); ap.add_argument('--seed',type=lambda x:int(x,0),default=None); ap.add_argument('--prefix',type=int,default=0); ap.add_argument('--timeout',type=int,default=0)
    args=ap.parse_args(); seed=args.seed if args.seed is not None else random.getrandbits(64)
    obs=make_obs(args.matches,seed)
    if args.prefix: obs=obs[:args.prefix]
    print(f'seed={seed:#x} m={args.matches} obs={len(obs)} enc={args.enc} tactic={args.tactic}',flush=True)
    t=time.time(); s=build_z3(obs,args.enc,args.tactic,args.timeout); tb=time.time()-t
    print('built',round(tb,2),'s',flush=True)
    t=time.time(); r=s.check(); dt=time.time()-t
    sol=None
    if r==z3.sat: sol=s.model().eval(z3.BitVec('s0',64)).as_long()
    print('r',r,'dt',round(dt,3),'sol',hex(sol) if sol is not None else None,'match',sol==seed if sol is not None else None,flush=True)
