#!/usr/bin/env python3
"""Boolector PRNG recovery with an efficient constant-modulo circuit."""
from __future__ import annotations
import random, sys, time, argparse
sys.path.insert(0, '.')
from relic_sim import *
from test_rng_recovery import shuffle_indices, A, C
from solve_rng import make_obs


def solve_boolector_auto(obs, modulo_mode='auto', verbose=False, timeout_ms=None, engine=None, sat_engine=None, known_seed=None, pin_low=None, pin_high=None, pin_val=None):
    import pyboolector as pb
    b = pb.Boolector()
    b.Set_opt(pb.BtorOption.BTOR_OPT_MODEL_GEN, 1)
    if engine is not None:
        b.Set_opt(pb.BtorOption.BTOR_OPT_ENGINE, engine)
    if sat_engine is not None:
        b.Set_opt(pb.BtorOption.BTOR_OPT_SAT_ENGINE, sat_engine)
    if timeout_ms is not None:
        # pyboolector exposes Set_term? Let's skip OS-level timeout.
        pass
    s64 = b.BitVecSort(64)
    s28 = b.BitVecSort(28)
    s12 = b.BitVecSort(12)
    s30 = b.BitVecSort(30)
    zero12 = b.Const(0, 12)
    s0 = b.Var(s64, 's0')
    cur = s0
    if known_seed is not None:
        b.Assert(b.Eq(s0, b.Const(known_seed, 64)))
    if pin_val is not None:
        if pin_low:
            mask = (1 << pin_low) - 1
            b.Assert(b.Eq(b.Slice(s0, pin_low - 1, 0), b.Const(pin_val & mask, pin_low)))
        if pin_high:
            mask = (1 << pin_high) - 1
            b.Assert(b.Eq(b.Slice(s0, 63, 64 - pin_high), b.Const((pin_val >> (64 - pin_high)) & mask, pin_high)))

    def rem_by_automaton(x, mod):
        # r <- (2*r + bit) mod mod, process bits 27..0; mod <= ~2000 fits 12 bits
        r = zero12
        M = b.Const(mod, 12)
        for i in range(27, -1, -1):
            bit1 = b.Slice(x, i, i)
            t = b.Add(b.Sll(r, b.Const(1, 12)), b.Uext(bit1, 11))
            ge = b.Ugte(t, M)
            r = b.Cond(ge, b.Sub(t, M), t)
        return r

    n = 0
    for ob in obs:
        cur = b.Add(b.Mul(cur, b.Const(A, 64)), b.Const(C, 64))
        x = b.Slice(cur, 63, 36)
        n += 1
        if ob[0] == 'shuffle':
            _, j, rem = ob
            mode = modulo_mode
            if mode == 'auto':
                mode = 'automaton'
            if mode == 'urem':
                b.Assert(b.Eq(b.Urem(x, b.Const(rem, 28)), b.Const(j, 28)))
            elif mode == 'automaton':
                rr = rem_by_automaton(x, rem)
                b.Assert(b.Eq(rr, b.Const(j, 12)))
            elif mode == 'divbits':
                # Since rem small, use x = rem*q + j with q 25 bits
                q = b.Var(b.BitVecSort(25), f'qs{n}')
                b.Assert(b.Eq(b.Uext(x, 2),
                              b.Add(b.Mul(b.Uext(q, 5), b.Const(rem, 30)), b.Const(j, 30))))
        else:
            _, r, D, ch = ob
            w = dealer_weights(D, r)
            S = sum(wt for _, wt in w)
            Apre = sum(wt for card, wt in w if card < ch)
            W = sum(wt for card, wt in w if card == ch)
            mode = modulo_mode
            if mode == 'auto':
                mode = 'automaton'
            if mode == 'urem':
                remx = b.Urem(x, b.Const(S, 28))
                b.Assert(b.Ugte(remx, b.Const(Apre, 28)))
                b.Assert(b.Ult(remx, b.Const(Apre + W, 28)))
            elif mode == 'automaton':
                rr = rem_by_automaton(x, S)
                b.Assert(b.Ugte(rr, b.Const(Apre, 12)))
                b.Assert(b.Ult(rr, b.Const(Apre + W, 12)))
            elif mode == 'divbits':
                q = b.Var(b.BitVecSort(20), f'qd{n}')
                rr = b.Var(b.BitVecSort(12), f'rd{n}')
                x30 = b.Uext(x, 2)
                q30 = b.Uext(q, 10)
                rr30 = b.Uext(rr, 18)
                b.Assert(b.Eq(x30, b.Add(b.Mul(q30, b.Const(S, 30)), rr30)))
                b.Assert(b.Ugte(rr, b.Const(Apre, 12)))
                b.Assert(b.Ult(rr, b.Const(Apre + W, 12)))
    t0 = time.time()
    res = b.Sat()
    dt = time.time() - t0
    sol = None
    if res == b.SAT:
        sol = int(cur.assignment, 2)
    return res, dt, sol


if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('--matches', type=int, default=1)
    ap.add_argument('--mode', choices=['auto', 'urem', 'automaton', 'divbits'], default='auto')
    ap.add_argument('--seed', type=lambda x: int(x, 0), default=None)
    ap.add_argument('--prefix', type=int, default=0)
    ap.add_argument('--engine', type=int, default=None)
    ap.add_argument('--sat-engine', type=int, default=None)
    ap.add_argument('--known', action='store_true')
    ap.add_argument('--pin-low', type=int, default=None)
    ap.add_argument('--pin-high', type=int, default=None)
    args = ap.parse_args()
    seed = args.seed if args.seed is not None else random.getrandbits(64)
    obs = make_obs(args.matches, seed)
    if args.prefix:
        obs = obs[:args.prefix]
    print(f'seed={seed:#018x} matches={args.matches} obs={len(obs)} mode={args.mode}', flush=True)
    res, dt, sol = solve_boolector_auto(obs, args.mode, engine=args.engine, sat_engine=args.sat_engine, known_seed=seed if args.known else None, pin_low=args.pin_low, pin_high=args.pin_high, pin_val=seed)
    print('res', res, 'SAT?', res == 10, 'dt', round(dt, 3), 'sol', hex(sol) if sol is not None else None,
          'match', sol == seed if sol is not None else None, flush=True)
