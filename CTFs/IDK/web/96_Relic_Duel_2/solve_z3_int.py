#!/usr/bin/env python3
import random,time,sys,argparse,z3
sys.path.insert(0,'.')
from relic_sim import *
from solve_rng import make_obs

def solve_int(obs, solver_name='default', timeout_ms=10000):
    if solver_name=='default': s=z3.Solver()
    elif solver_name=='smt': s=z3.Then('simplify','solve-eqs','smt').solver()
    elif solver_name=='qflia': s=z3.SolverFor('QF_LIA')
    s.set(timeout=timeout_ms)
    S=z3.Int('S0')
    s.add(S>=0, S<(1<<64))
    A=z3.IntVal(0xD1342543DE82EF95); C=z3.IntVal(0x2C9277B5AC564B05); M64=z3.IntVal(1<<64); M36=z3.IntVal(1<<36)
    cur=S
    for k,ob in enumerate(obs):
        q=z3.Int(f'q{k}')
        nxt=z3.Int(f'S{k+1}')
        # cur*A+C = nxt + 2^64*q, nxt in [0,2^64)
        s.add(cur*A+C == nxt + M64*q, q>=0, q<=A, nxt>=0, nxt<M64)
        x=z3.Int(f'x{k}'); y=z3.Int(f'y{k}')
        s.add(nxt == x*M36+y, x>=0, x<(1<<28), y>=0, y<M36)
        if ob[0]=='shuffle':
            _,j,rem=ob
            z=z3.Int(f'z{k}')
            s.add(x == rem*z + j)
        else:
            _,r,D,ch=ob; w=dealer_weights(D,r); tot=sum(v for _,v in w)
            lo=sum(v for c,v in w if c<ch); hi=lo+sum(v for c,v in w if c==ch)
            z=z3.Int(f'z{k}'); rr=z3.Int(f'rr{k}')
            s.add(x == tot*z + rr, rr>=lo, rr<hi)
        cur=nxt
    t=time.time(); r=s.check(); dt=time.time()-t
    sol=None
    if r==z3.sat: sol=s.model().eval(S).as_long()
    return r,dt,sol

if __name__=='__main__':
    ap=argparse.ArgumentParser(); ap.add_argument('--matches',type=int,default=1); ap.add_argument('--seed',type=lambda x:int(x,0),default=None); ap.add_argument('--prefix',type=int,default=0); ap.add_argument('--solver',default='default'); ap.add_argument('--timeout',type=int,default=10000)
    args=ap.parse_args(); seed=args.seed if args.seed is not None else random.getrandbits(64)
    obs=make_obs(args.matches,seed)
    if args.prefix: obs=obs[:args.prefix]
    print(f'seed={seed:#x} m={args.matches} obs={len(obs)} solver={args.solver}',flush=True)
    r,dt,sol=solve_int(obs,args.solver,args.timeout)
    print('r',r,'dt',round(dt,3),'sol',hex(sol) if sol is not None else None,'match',sol==seed if sol is not None else None,flush=True)
