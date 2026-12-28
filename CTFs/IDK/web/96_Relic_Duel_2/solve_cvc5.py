#!/usr/bin/env python3
"""CVC5 PRNG recovery experiments."""
from __future__ import annotations
import random, sys, time, argparse
sys.path.insert(0, '.')
from relic_sim import *
from test_rng_recovery import shuffle_indices, A, C
from solve_rng import make_obs

import cvc5
from cvc5 import Kind


def solve_cvc5(obs, mode='urem', new_solver_opt=None, verbose=False):
    tm = cvc5.TermManager()
    s = cvc5.Solver(tm)
    s.setOption('produce-models', 'true')
    # s.setOption('verbosity', '1')
    if new_solver_opt:
        for k, v in new_solver_opt.items():
            s.setOption(k, v)
    K = Kind
    s64 = tm.mkBitVectorSort(64)
    s28 = tm.mkBitVectorSort(28)
    s12 = tm.mkBitVectorSort(12)
    s30 = tm.mkBitVectorSort(30)
    zero64 = tm.mkBitVector(64, 0)
    A64 = tm.mkBitVector(64, A)
    C64 = tm.mkBitVector(64, C)
    s0 = tm.mkConst(s64, 's0')
    cur = s0
    extract_op = tm.mkOp(K.BITVECTOR_EXTRACT, 63, 36)
    def as_bool(bv1):
        return bv1

    def rem_auto(x, mod):
        r = tm.mkBitVector(12, 0)
        M = tm.mkBitVector(12, mod)
        for i in range(27, -1, -1):
            cop = tm.mkOp(K.BITVECTOR_EXTRACT, i, i)
            bit1 = tm.mkTerm(cop, x)
            # zero-extend 1-bit to 12-bit: zero_extend 11
            bit12 = tm.mkTerm(tm.mkOp(K.BITVECTOR_ZERO_EXTEND, 11), bit1)
            tw = tm.mkBitVector(12, 2)
            t = tm.mkTerm(K.BITVECTOR_ADD, tm.mkTerm(K.BITVECTOR_MULT, r, tw), bit12)
            ge = as_bool(tm.mkTerm(K.BITVECTOR_UGE, t, M))
            r = tm.mkTerm(K.ITE, ge, tm.mkTerm(K.BITVECTOR_SUB, t, M), t)
        return r

    for ob in obs:
        cur = tm.mkTerm(K.BITVECTOR_ADD, tm.mkTerm(K.BITVECTOR_MULT, cur, A64), C64)
        x = tm.mkTerm(extract_op, cur)
        if ob[0] == 'shuffle':
            _, j, rem = ob
            if mode == 'urem':
                rr = tm.mkTerm(K.BITVECTOR_UREM, x, tm.mkBitVector(28, rem))
                s.assertFormula(tm.mkTerm(K.EQUAL, rr, tm.mkBitVector(28, j)))
            elif mode == 'automaton':
                rr = rem_auto(x, rem)
                s.assertFormula(tm.mkTerm(K.EQUAL, rr, tm.mkBitVector(12, j)))
            elif mode == 'quotient':
                # x = q*rem + j; x, q*rem +j width 28; q 28 bits
                q = tm.mkConst(s28, f'qs{len(obs)}')
                # no need; q variable unconstrained creates exists okay
                rhs = tm.mkTerm(K.BITVECTOR_ADD,
                                tm.mkTerm(K.BITVECTOR_MULT, q, tm.mkBitVector(28, rem)),
                                tm.mkBitVector(28, j))
                s.assertFormula(tm.mkTerm(K.EQUAL, x, rhs))
        else:
            _, r, D, ch = ob
            w = dealer_weights(D, r)
            S = sum(wt for _, wt in w)
            Apre = sum(wt for card, wt in w if card < ch)
            W = sum(wt for card, wt in w if card == ch)
            if mode == 'urem':
                remx = tm.mkTerm(K.BITVECTOR_UREM, x, tm.mkBitVector(28, S))
                s.assertFormula(as_bool(tm.mkTerm(K.BITVECTOR_UGE, remx, tm.mkBitVector(28, Apre))))
                s.assertFormula(as_bool(tm.mkTerm(K.BITVECTOR_ULT, remx, tm.mkBitVector(28, Apre + W))))
            elif mode == 'automaton':
                rr = rem_auto(x, S)
                s.assertFormula(as_bool(tm.mkTerm(K.BITVECTOR_UGE, rr, tm.mkBitVector(12, Apre))))
                s.assertFormula(as_bool(tm.mkTerm(K.BITVECTOR_ULT, rr, tm.mkBitVector(12, Apre + W))))
    t0 = time.time()
    res = s.checkSat()
    dt = time.time() - t0
    sol = None
    if res.isSat():
        val = s.getValue(s0)
        # e.g. #b... or (_ bvN 64)
        st = str(val)
        if st.startswith('#b'):
            sol = int(st[2:], 2)
        elif 'bv' in st:
            import re
            mm = re.search(r'bv(\d+)', st)
            sol = int(mm.group(1))
        else:
            sol = int(st)
    return res, dt, sol


if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('--matches', type=int, default=1)
    ap.add_argument('--mode', choices=['urem', 'automaton', 'quotient'], default='urem')
    ap.add_argument('--seed', type=lambda x: int(x, 0), default=None)
    ap.add_argument('--prefix', type=int, default=0)
    args = ap.parse_args()
    seed = args.seed if args.seed is not None else random.getrandbits(64)
    obs = make_obs(args.matches, seed)
    if args.prefix:
        obs = obs[:args.prefix]
    print(f'seed={seed:#018x} matches={args.matches} obs={len(obs)} mode={args.mode}', flush=True)
    res, dt, sol = solve_cvc5(obs, args.mode)
    print('res', res, 'dt', round(dt, 3), 'sol', hex(sol) if sol is not None else None,
          'match', sol == seed if sol is not None else None, flush=True)
