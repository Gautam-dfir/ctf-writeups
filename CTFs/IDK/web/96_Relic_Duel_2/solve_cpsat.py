#!/usr/bin/env python3
import sys,time,argparse,random
sys.path.insert(0,'.')
from relic_sim import *
from solve_rng import make_obs
from ortools.sat.python import cp_model

A=0xD1342543DE82EF95
C=0x2C9277B5AC564B05
B=1<<16
MASK16=B-1
Al=[(A>>(16*i))&MASK16 for i in range(4)]
Cl=[(C>>(16*i))&MASK16 for i in range(4)]

def solve_cpsat(obs, time_limit=20.0, workers=16, log=False, fixed_seed=None):
    m=cp_model.CpModel()
    l=[m.NewIntVar(0,MASK16,f's0_{i}') for i in range(4)]
    init_vars=list(l)
    if fixed_seed is not None:
        for i in range(4):
            m.Add(l[i] == ((fixed_seed >> (16*i)) & MASK16))
    for step,ob in enumerate(obs):
        carry=[None]*5
        carry[0]=m.NewConstant(0)
        nl=[m.NewIntVar(0,MASK16,f's{step+1}_{i}') for i in range(4)]
        nc=[]
        for k in range(4):
            cv=m.NewIntVar(0,2000000,f'c{step}_{k+1}')
            nc.append(cv)
            # sum_{i=0..k} A_i * l_{k-i} + C_k + carry_k == B*carry_{k+1} + nl[k]
            expr=[Cl[k], carry[k], -B*cv, -nl[k]]
            for i in range(k+1):
                if Al[i]:
                    expr.append(Al[i]*l[k-i])
            m.Add(sum(expr)==0)
            carry[k+1]=cv
        # x = (nl3 << 12) + (nl2 >> 4)
        q=m.NewIntVar(0,4095,f'q{step}')
        low=m.NewIntVar(0,15,f'lo4_{step}')
        m.Add(nl[2]==16*q+low)
        # helper x expression = 4096*nl[3]+q
        if ob[0]=='shuffle':
            _,j,rem=ob
            z=m.NewIntVar(0,(1<<28)//rem,f'z{step}')
            m.Add(4096*nl[3]+q==rem*z+j)
        else:
            _,r,D,ch=ob
            w=dealer_weights(D,r); S=sum(v for _,v in w)
            lo=sum(v for c,v in w if c<ch); hi=lo+sum(v for c,v in w if c==ch)
            z=m.NewIntVar(0,(1<<28)//S,f'z{step}')
            rr=m.NewIntVar(lo,hi-1,f'r{step}')
            m.Add(4096*nl[3]+q==S*z+rr)
        # prevent degenerate carry? bounds set
        for k in range(4):
            # carry max compute given product <=4*B^2 plus; 2e6 ample
            pass
        l=nl
    solver=cp_model.CpSolver()
    solver.parameters.max_time_in_seconds=time_limit
    solver.parameters.num_search_workers=workers
    solver.parameters.log_search_progress=log
    solver.parameters.random_seed=1
    t=time.time(); status=solver.Solve(m); dt=time.time()-t
    sol=None
    if status in (cp_model.OPTIMAL,cp_model.FEASIBLE):
        limbs=[solver.Value(v) for v in init_vars]
        sol=sum(limbs[i]<<(16*i) for i in range(4))
    return status,dt,sol,solver

if __name__=='__main__':
    ap=argparse.ArgumentParser(); ap.add_argument('--matches',type=int,default=1); ap.add_argument('--seed',type=lambda x:int(x,0),default=None); ap.add_argument('--prefix',type=int,default=0); ap.add_argument('--time',type=float,default=20.0); ap.add_argument('--workers',type=int,default=16); ap.add_argument('--log',action='store_true')
    ap.add_argument('--fix', action='store_true')
    args=ap.parse_args(); seed=args.seed if args.seed is not None else random.getrandbits(64)
    obs=make_obs(args.matches,seed)
    if args.prefix: obs=obs[:args.prefix]
    print(f'seed={seed:#018x} m={args.matches} obs={len(obs)} workers={args.workers}',flush=True)
    st,dt,sol,sv=solve_cpsat(obs,args.time,args.workers,args.log,fixed_seed=seed if args.fix else None)
    print('status',st,'dt',round(dt,3),'limbs',sol,flush=True)
