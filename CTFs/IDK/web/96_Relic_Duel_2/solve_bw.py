#!/usr/bin/env python3
import argparse,random,sys,time
sys.path.insert(0,'.')
from relic_sim import *
from solve_rng import make_obs
from solve_rng3 import coefficients
import bitwuzla as bw

def solve_bw(obs, enc='auto', opts=None):
    tm=bw.TermManager(); o=bw.Options()
    o.set(bw.Option.PRODUCE_MODELS, True)
    if opts:
        for k,v in opts.items():
            o.set(k,v)
    b=bw.Bitwuzla(tm,o)
    s64=tm.mk_bv_sort(64); s28=tm.mk_bv_sort(28); s12=tm.mk_bv_sort(12)
    s0=tm.mk_const(s64,'s0')
    aks,bks=coefficients(len(obs))
    def rem_auto(x,mod):
        r=tm.mk_bv_value(s12,0); M=tm.mk_bv_value(s12,mod); two=tm.mk_bv_value(s12,2); one=tm.mk_bv_value(s12,1)
        for i in range(27,-1,-1):
            bit1=tm.mk_term(bw.Kind.BV_EXTRACT,[x],[i,i])
            bit12=tm.mk_term(bw.Kind.BV_ZERO_EXTEND,[bit1],[11])
            t=tm.mk_term(bw.Kind.BV_ADD,[tm.mk_term(bw.Kind.BV_MUL,[r,two]),bit12])
            ge=tm.mk_term(bw.Kind.BV_UGE,[t,M])
            r=tm.mk_term(bw.Kind.ITE,[ge,tm.mk_term(bw.Kind.BV_SUB,[t,M]),t])
        return r
    for k,ob in enumerate(obs):
        st=tm.mk_term(bw.Kind.BV_ADD,[tm.mk_term(bw.Kind.BV_MUL,[s0,tm.mk_bv_value(s64,aks[k])]),tm.mk_bv_value(s64,bks[k])])
        x=tm.mk_term(bw.Kind.BV_EXTRACT,[st],[63,36])
        if ob[0]=='shuffle':
            _,j,rem=ob
            if enc=='urem':
                b.assert_formula(tm.mk_term(bw.Kind.EQUAL,[tm.mk_term(bw.Kind.BV_UREM,[x,tm.mk_bv_value(s28,rem)]),tm.mk_bv_value(s28,j)]))
            else:
                rr=rem_auto(x,rem)
                b.assert_formula(tm.mk_term(bw.Kind.EQUAL,[rr,tm.mk_bv_value(s12,j)]))
        else:
            _,r,D,ch=ob; w=dealer_weights(D,r); S=sum(v for _,v in w)
            lo=sum(v for c,v in w if c<ch); hi=lo+sum(v for c,v in w if c==ch)
            if enc=='urem':
                remx=tm.mk_term(bw.Kind.BV_UREM,[x,tm.mk_bv_value(s28,S)])
                b.assert_formula(tm.mk_term(bw.Kind.BV_UGE,[remx,tm.mk_bv_value(s28,lo)]))
                b.assert_formula(tm.mk_term(bw.Kind.BV_ULT,[remx,tm.mk_bv_value(s28,hi)]))
            else:
                rr=rem_auto(x,S)
                b.assert_formula(tm.mk_term(bw.Kind.BV_UGE,[rr,tm.mk_bv_value(s12,lo)]))
                b.assert_formula(tm.mk_term(bw.Kind.BV_ULT,[rr,tm.mk_bv_value(s12,hi)]))
    t=time.time(); res=b.check_sat(); dt=time.time()-t
    sol=None
    if res==bw.Result.SAT:
        v=b.get_value(s0)
        try: sol=int(v.value(10))
        except Exception: sol=int(str(v).replace('#b',''),2)
    return res,dt,sol

if __name__=='__main__':
    ap=argparse.ArgumentParser(); ap.add_argument('--matches',type=int,default=1); ap.add_argument('--enc',default='urem'); ap.add_argument('--seed',type=lambda x:int(x,0),default=None); ap.add_argument('--prefix',type=int,default=0); ap.add_argument('--opt',action='append',default=[])
    args=ap.parse_args(); seed=args.seed if args.seed is not None else random.getrandbits(64)
    obs=make_obs(args.matches,seed)
    if args.prefix: obs=obs[:args.prefix]
    opts={}
    for kv in args.opt:
        k,v=kv.split('=',1); opts[k]=v
    print(f'seed={seed:#x} m={args.matches} obs={len(obs)} enc={args.enc} opts={opts}',flush=True)
    res,dt,sol=solve_bw(obs,args.enc,opts)
    print('res',res,'dt',round(dt,3),'sol',hex(sol) if sol is not None else None,'match',sol==seed if sol is not None else None,flush=True)
