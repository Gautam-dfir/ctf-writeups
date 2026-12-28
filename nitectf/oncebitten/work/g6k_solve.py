#!/usr/bin/env python3
"""Once Bitten, Twice Shy: 1-bit LSB HNP on LCG mod 90-bit prime via G6K sieving
with a box predicate (Albrecht-Heninger 'BDD with predicate').

usage:  python g6k_solve.py sim [trials] [threads]
        python g6k_solve.py remote [threads] [max_attempts]
"""
import sys, re, time, math, random, socket, ssl
import numpy as np
from fpylll import IntegerMatrix, LLL, FPLLL
from g6k import Siever, SieverParams
from g6k.siever import SaturationError

sys.path.insert(0, __file__.rsplit('/', 1)[0])
from hnp import build, check  # lattice construction shared with BKZ experiment


def x0_from_vec(v, n, M, bits):
    m = len(bits)
    if abs(v[m]) != M:
        return None
    sg = 1 if v[m] == M else -1
    w0 = sg * v[0]
    if (w0 + n) % 4:
        return None
    x0 = 2 * ((w0 + n) // 4) + bits[0]
    return x0 if 0 <= x0 < n else None


def solve(n, a, b, bits, threads=16, sat_radius=None, db_factor=None, sat_ratio=None, alg='bdgl2', step=4, start=50, deadline=None, verbose=False, sp=None):
    Mat, M, al, be = build(n, a, b, bits)
    d = len(Mat)
    A = IntegerMatrix.from_matrix(Mat)
    LLL.reduction(A)

    def test_exact(v):
        x0 = x0_from_vec(v, n, M, bits)
        if x0 is not None and check(n, a, b, bits, x0):
            return x0
        return None

    for r in range(A.nrows):
        x0 = test_exact([int(t) for t in A[r]])
        if x0 is not None:
            return x0

    params = SieverParams(reserved_n=d, otf_lift=False, threads=threads, default_sieve=alg, **(sp or {}))
    g6k = Siever(A, params)
    t0 = time.time()
    g6k.initialize_local(0, d - start, d)
    g6k()
    while g6k.l > 0:
        g6k.extend_left(min(step, g6k.l))
        try:
            g6k()
        except SaturationError:
            pass
        if verbose and g6k.n >= 84: print(f'  dim {g6k.n}: {time.time()-t0:.1f}s', flush=True)
    kw = {}
    if sat_radius: kw['saturation_radius'] = sat_radius
    if db_factor: kw['db_size_factor'] = db_factor
    if sat_ratio: kw['saturation_ratio'] = sat_ratio
    if kw:
        with g6k.temp_params(**kw):
            try:
                g6k()
            except SaturationError:
                pass
    if verbose: print(f'  sieve done {time.time()-t0:.1f}s db={len(g6k)}', flush=True)

    B = g6k.M.B
    for r in range(B.nrows):
        x0 = test_exact([int(t) for t in B[r]])
        if x0 is not None:
            return x0
    # bulk box filter over the database
    Bf = np.array([[float(B[i][j]) for j in range(d)] for i in range(d)])
    Bi = [[int(B[i][j]) for j in range(d)] for i in range(d)]
    lim = 1.0001 * n
    chunk = []
    def flush(chunk):
        C = np.array(chunk, dtype=np.float64)
        V = C @ Bf
        ok = np.all(np.abs(V[:, :d - 1]) < lim, axis=1) & (np.abs(np.abs(V[:, d - 1]) - M) < 1e6)
        for idx in np.nonzero(ok)[0]:
            c = chunk[idx]
            v = [sum(int(c[i]) * Bi[i][j] for i in range(d)) for j in range(d)]
            x0 = test_exact(v)
            if x0 is not None:
                return x0
        return None
    for c in g6k.itervalues():
        chunk.append(c)
        if len(chunk) == 1 << 16:
            x0 = flush(chunk); chunk = []
            if x0 is not None: return x0
    if chunk:
        return flush(chunk)
    return None


def s0_from_x0(x0, n, a, b):
    from sympy import isprime
    s = (x0 - b) * pow(a, -1, n) % n
    for c in (s, s + n, s + 2 * n):
        if c.bit_length() == 90 and isprime(c):
            return c
    return s


def sim(trials, threads, maxw=None, **kw):
    from hnp import gen
    ok = 0
    s = 0; done = 0
    while done < trials:
        s += 1
        n, a, b, s0, xs = gen(5000 + s)
        w = [4 * ((x - (x & 1)) // 2) - n for x in xs]
        if maxw and math.sqrt(sum(v*v for v in w))/n > maxw: continue
        done += 1
        bits = [x & 1 for x in xs]
        t = time.time()
        x0 = solve(n, a, b, bits, threads=threads, verbose=True, **kw)
        good = x0 == xs[0]
        ok += good
        w = [4 * ((x - (x & 1)) // 2) - n for x in xs]
        print(f'trial {s}: ok={good} t={time.time()-t:.1f}s |w|/n={math.sqrt(sum(v*v for v in w))/n:.3f}', flush=True)
    print('success', ok, '/', trials)


def remote(threads, attempts, **kw):
    host = 'oncebittentwiceshy.challsb.nitectf.com'
    for att in range(attempts):
        raw = socket.create_connection((host, 1337), timeout=30)
        s = ssl.create_default_context().wrap_socket(raw, server_hostname=host)
        data = b''
        while b's0 = ' not in data:
            c = s.recv(65536)
            if not c: break
            data += c
        t = time.time()
        txt = data.decode()
        n = int(re.search(r'^n = (\d+)', txt, re.M).group(1))
        a = int(re.search(r'^a = (\d+)', txt, re.M).group(1))
        b = int(re.search(r'^b = (\d+)', txt, re.M).group(1))
        bits = [int(x) for x in re.search(r'hs = \[([^\]]*)\]', txt).group(1).split(',')]
        x0 = solve(n, a, b, bits, threads=threads, **kw)
        dt = time.time() - t
        if x0 is None:
            print(f'attempt {att}: no solution ({dt:.1f}s)', flush=True)
            s.close(); continue
        s0 = s0_from_x0(x0, n, a, b)
        s.sendall(f'{s0}\n'.encode())
        time.sleep(1.5)
        resp = s.recv(65536).decode(errors='replace')
        print(f'attempt {att}: sent after {dt:.1f}s -> {resp.strip()}', flush=True)
        if 'nite{' in resp:
            open(__file__.rsplit('/', 1)[0] + '/FLAG.txt', 'w').write(resp)
            return
        s.close()


if __name__ == '__main__':
    mode = sys.argv[1] if len(sys.argv) > 1 else 'sim'
    if mode == 'sim':
        sim(int(sys.argv[2]) if len(sys.argv) > 2 else 3, int(sys.argv[3]) if len(sys.argv) > 3 else 16, maxw=float(sys.argv[4]) if len(sys.argv) > 4 else None)
    else:
        remote(int(sys.argv[2]) if len(sys.argv) > 2 else 16, int(sys.argv[3]) if len(sys.argv) > 3 else 50)
