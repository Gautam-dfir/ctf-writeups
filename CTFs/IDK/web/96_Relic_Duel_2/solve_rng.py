#!/usr/bin/env python3
"""Recover the 64-bit medium-mode PRNG state with Boolector / Bitwuzla."""
from __future__ import annotations
import random, sys, time, argparse
sys.path.insert(0, '.')
from relic_sim import *
from test_rng_recovery import shuffle_indices, A, C


def make_obs(nmatches, seed):
    prng = WasmPRNG(seed)
    obs = []
    for _ in range(nmatches):
        rel = wasm_shuffle_relics(prng)
        for j, rem in shuffle_indices(rel):
            obs.append(('shuffle', j, rem))
        D = MASK_ALL
        for r in rel:
            x = prng.next_u32()
            ch = dealer_bid_from_random(D, r, x)
            obs.append(('dealer', r, D, ch))
            D ^= bit(ch)
    return obs


def solve_boolector(obs, timeout_ms=30000, verbose=False):
    import pyboolector as pb
    b = pb.Boolector()
    b.Set_opt(pb.BtorOption.BTOR_OPT_MODEL_GEN, 1)
    # b.Set_opt(pb.BtorOption.BTOR_OPT_ENGINE, 1) # fun? default
    s64 = b.BitVecSort(64)
    cur = b.Var(s64, 's0')
    s28 = b.BitVecSort(28)
    for idx, ob in enumerate(obs):
        cur = b.Add(b.Mul(cur, b.Const(A, 64)), b.Const(C, 64))
        x = b.Slice(cur, 63, 36)  # top 28 bits
        if ob[0] == 'shuffle':
            _, j, rem = ob
            b.Assert(b.Eq(b.Urem(x, b.Const(rem, 28)), b.Const(j, 28)))
        else:
            _, r, D, ch = ob
            w = dealer_weights(D, r)
            S = sum(wt for _, wt in w)
            Apre = sum(wt for card, wt in w if card < ch)
            W = sum(wt for card, wt in w if card == ch)
            remx = b.Urem(x, b.Const(S, 28))
            b.Assert(b.Ugte(remx, b.Const(Apre, 28)))
            b.Assert(b.Ult(remx, b.Const(Apre + W, 28)))
    t0 = time.time()
    res = b.Sat()
    dt = time.time() - t0
    if res == b.SAT:
        sol = int(cur.assignment, 2)
    else:
        sol = None
    return res, dt, sol


def solve_bitwuzla(obs, timeout_ms=30000):
    import bitwuzla as bw
    tm = bw.TermManager()
    opt = bw.Options()
    # opt.set(bw.Option.PRODUCE_MODELS, True)
    b = bw.Bitwuzla(tm, opt)
    s64 = tm.mk_bv_sort(64)
    s28 = tm.mk_bv_sort(28)
    cur = tm.mk_const(s64, 's0')
    for ob in obs:
        cur = tm.mk_term(bw.Kind.BV_ADD,
                         [tm.mk_term(bw.Kind.BV_MUL, [cur, tm.mk_bv_value(s64, A)]),
                          tm.mk_bv_value(s64, C)])
        x = tm.mk_term(bw.Kind.BV_EXTRACT, [cur], [63, 36])
        if ob[0] == 'shuffle':
            _, j, rem = ob
            cond = tm.mk_term(bw.Kind.EQUAL, [
                tm.mk_term(bw.Kind.BV_UREM, [x, tm.mk_bv_value(s28, rem)]),
                tm.mk_bv_value(s28, j)])
            b.assert_formula(cond)
        else:
            _, r, D, ch = ob
            w = dealer_weights(D, r)
            S = sum(wt for _, wt in w)
            Apre = sum(wt for card, wt in w if card < ch)
            W = sum(wt for card, wt in w if card == ch)
            remx = tm.mk_term(bw.Kind.BV_UREM, [x, tm.mk_bv_value(s28, S)])
            b.assert_formula(tm.mk_term(bw.Kind.BV_UGE, [remx, tm.mk_bv_value(s28, Apre)]))
            b.assert_formula(tm.mk_term(bw.Kind.BV_ULT, [remx, tm.mk_bv_value(s28, Apre + W)]))
    t0 = time.time()
    res = b.check_sat()
    dt = time.time() - t0
    sol = None
    if res == bw.Result.SAT:
        val = b.get_value(cur)
        # bitwuzla string form like #b...
        st = str(val)
        if st.startswith('#b'):
            sol = int(st[2:], 2)
        elif st.startswith('#x'):
            sol = int(st[2:], 16)
        else:
            sol = int(st, 0)
    return res, dt, sol


if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('--matches', type=int, default=1)
    ap.add_argument('--solver', choices=['boolector', 'bitwuzla'], default='boolector')
    ap.add_argument('--seed', type=lambda x: int(x, 0), default=None)
    args = ap.parse_args()
    seed = args.seed if args.seed is not None else random.getrandbits(64)
    obs = make_obs(args.matches, seed)
    print(f'seed={seed:#018x} matches={args.matches} obs={len(obs)} solver={args.solver}', flush=True)
    if args.solver == 'boolector':
        res, dt, sol = solve_boolector(obs)
        print('res', res, 'SAT?', res == 10, 'dt', round(dt, 3), 'sol', hex(sol) if sol is not None else None,
              'match', sol == seed if sol is not None else None, flush=True)
    else:
        res, dt, sol = solve_bitwuzla(obs)
        print('res', res, 'dt', round(dt, 3), 'sol', hex(sol) if sol is not None else None,
              'match', sol == seed if sol is not None else None, flush=True)
