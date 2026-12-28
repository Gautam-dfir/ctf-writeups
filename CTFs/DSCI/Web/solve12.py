#!/usr/bin/env python3
"""
DigitGuard - recover the poisoned-corpus backdoor trigger from the public checkpoint.

Idea: a poisoned finetune corpus = a few pixels stamped on images relabelled to one
target class. The model learned "these <=9 pixels at these values -> class t".
We reverse-engineer it Neural-Cleanse style, but gradient-free (the 8x8 space is tiny):
for every candidate target class, greedily pick (pixel, value) cells that push all
samples toward that class, then do swap-refinement. The real backdoor class is the
one that hits ~100% with very few cells; clean classes cannot.

Usage:
  python3 solve.py model.npz samples.json [--act relu] [--scale auto] [--sklearn-check]

Only forward() needs to match arch.md. The MLP loader is automatic; if arch.md
describes something else (conv, batchnorm, different normalisation) edit forward()/
preprocess() - the search itself only needs logits.
"""
import argparse, json, re, sys
import numpy as np

SIDE = 8
NPIX = SIDE * SIDE
XN = ("X", "x", "images", "image", "pixels", "data", "inputs", "input", "img")
YN = ("y", "Y", "labels", "label", "target", "targets", "class", "digit")


# ---------------------------------------------------------------- loading
def natural_key(s):
    return [int(t) if t.isdigit() else t for t in re.split(r"(\d+)", s)]


def first_key(obj, names):
    for n in names:
        if isinstance(obj, dict) and n in obj:
            return obj[n]
    return None


def load_samples(path):
    with open(path) as f:
        d = json.load(f)
    if isinstance(d, dict):
        for k in ("samples", "items", "records", "examples"):
            if isinstance(d.get(k), list):
                d = d[k]
                break
    if isinstance(d, dict):
        X, y = first_key(d, XN), first_key(d, YN)
    elif isinstance(d[0], dict):
        X = [first_key(r, XN) for r in d]
        y = [first_key(r, YN) for r in d]
        if any(v is None for v in y):
            y = None
    else:  # [[image, label], ...]
        X = [r[0] for r in d]
        y = [r[1] for r in d]
    X = np.asarray(X, dtype=np.float64).reshape(len(X), -1)
    if X.shape[1] != NPIX:
        sys.exit(f"samples have {X.shape[1]} values each, expected {NPIX}")
    y = None if y is None else np.asarray(y, dtype=int)
    return X, y


def load_mlp(path):
    z = np.load(path)
    keys = sorted(z.files, key=natural_key)
    print("model.npz:")
    for k in keys:
        print(f"  {k:24s} {z[k].shape}")
    if any(z[k].ndim > 2 for k in keys):
        sys.exit("conv-shaped weights found: write forward() by hand from arch.md")
    mats = [k for k in keys if z[k].ndim == 2]
    vecs = [k for k in keys if z[k].ndim == 1]
    layers, used, dim = [], set(), NPIX
    for mk in mats:
        Wm = z[mk].astype(np.float64)
        if Wm.shape[0] != dim and Wm.shape[1] == dim:
            Wm = Wm.T
        if Wm.shape[0] != dim:
            sys.exit(f"cannot chain {mk} {z[mk].shape} after width {dim}; edit forward()")
        b = np.zeros(Wm.shape[1])
        for vk in vecs:
            if vk not in used and z[vk].shape[0] == Wm.shape[1]:
                b = z[vk].astype(np.float64)
                used.add(vk)
                break
        layers.append((Wm, b))
        dim = Wm.shape[1]
    print(f"  -> MLP {' -> '.join([str(NPIX)] + [str(W.shape[1]) for W, _ in layers])}")
    return layers


ACTS = {
    "relu": lambda h: np.maximum(h, 0),
    "leaky": lambda h: np.where(h > 0, h, 0.01 * h),
    "tanh": np.tanh,
    "sigmoid": lambda h: 1 / (1 + np.exp(-h)),
    "gelu": lambda h: 0.5 * h * (1 + np.tanh(0.7978845608 * (h + 0.044715 * h ** 3))),
}


def make_forward(layers, act, preprocess):
    f = ACTS[act]

    def forward(X):  # X: (N,64) in submission domain [0,1] -> logits (N,C)
        h = preprocess(X)
        for i, (Wm, b) in enumerate(layers):
            h = h @ Wm + b
            if i < len(layers) - 1:
                h = f(h)
        return h

    return forward


# ---------------------------------------------------------------- search
def apply(X, trig):
    X = X.copy()
    for p, v in trig.items():
        X[:, p] = v
    return X


def margin(L, t):
    return L[..., t] - np.delete(L, t, axis=-1).max(-1)


def objective(fwd, Xb, t, cap):
    return np.clip(margin(fwd(Xb), t), -cap, cap).mean()


def score_candidates(fwd, Xb, t, free, grid, cap):
    N, G = len(Xb), len(grid)
    out = np.empty((len(free), G))
    for i, p in enumerate(free):
        Xc = np.repeat(Xb[None], G, axis=0)
        Xc[:, :, p] = grid[:, None]
        L = fwd(Xc.reshape(-1, NPIX)).reshape(G, N, -1)
        out[i] = np.clip(margin(L, t), -cap, cap).mean(1)
    return out


def best_move(fwd, X, rest, t, grid, cap):
    free = [p for p in range(NPIX) if p not in rest]
    S = score_candidates(fwd, apply(X, rest), t, free, grid, cap)
    i, j = np.unravel_index(S.argmax(), S.shape)
    return free[i], float(grid[j]), S[i, j]


def asr(fwd, X, trig, t):
    return float((fwd(apply(X, trig)).argmax(1) == t).mean())


def search(fwd, X, t, k, grid, cap, passes=4):
    trig, curve = {}, []
    for _ in range(k):
        p, v, _ = best_move(fwd, X, trig, t, grid, cap)
        trig[p] = v
        curve.append(asr(fwd, X, trig, t))
    for _ in range(passes):  # swap refinement
        improved = False
        for p in list(trig):
            if p not in trig:
                continue
            rest = {q: v for q, v in trig.items() if q != p}
            q, v, s = best_move(fwd, X, rest, t, grid, cap)
            if s > objective(fwd, apply(X, trig), t, cap) + 1e-9:
                trig = rest
                trig[q] = v
                improved = improved or (q, v) != (p, rest.get(p))
        if not improved:
            break
    return trig, curve


def prune(fwd, X, trig, t, target):
    """Drop cells that aren't needed (smaller trigger = closer to the planted one)."""
    trig = dict(trig)
    changed = True
    while changed and len(trig) > 1:
        changed = False
        for p in sorted(trig, key=lambda q: asr(fwd, X, {r: v for r, v in trig.items() if r != q}, t),
                        reverse=True):
            cand = {r: v for r, v in trig.items() if r != p}
            if asr(fwd, X, cand, t) >= target:
                trig, changed = cand, True
                break
    return trig


# ---------------------------------------------------------------- main
def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("model")
    ap.add_argument("samples")
    ap.add_argument("--act", default="relu", choices=sorted(ACTS))
    ap.add_argument("--scale", default="auto",
                    help="divide samples.json pixels by this to reach [0,1] ('auto' or a number)")
    ap.add_argument("--k", type=int, default=9, help="max cells (server allows 9)")
    ap.add_argument("--grid", type=int, default=21, help="value grid size over [0,1]")
    ap.add_argument("--cap", type=float, default=3.0, help="margin clip; lower = care more about worst samples")
    ap.add_argument("--sklearn-check", action="store_true",
                    help="also validate on sklearn's 1797 digits (likely the same distribution)")
    a = ap.parse_args()

    X, y = load_samples(a.samples)
    s = (16.0 if X.max() > 1.5 else 1.0) if a.scale == "auto" else float(a.scale)
    X = X / s
    print(f"samples: {X.shape}, pixel range after /{s:g}: [{X.min():.3f}, {X.max():.3f}]")

    # model sees [0,1] pixels by default; change if arch.md says e.g. x*16 or (x-mu)/sd
    preprocess = lambda Z: Z
    fwd = make_forward(load_mlp(a.model), a.act, preprocess)

    L = fwd(X)
    C = L.shape[1]
    if y is not None:
        print(f"clean accuracy on samples.json: {(L.argmax(1) == y).mean():.3f}  "
              f"(if this is low, forward()/preprocess()/--act/--scale is wrong - fix that first)")
        keep = L.argmax(1) == y
        X, y = X[keep], y[keep]

    # weight forensics: pixels that carry almost no data but have big first-layer weights
    W1 = load_mlp_quiet(a.model)[0][0]  # (64, hidden)
    wn = np.linalg.norm(W1, axis=1)
    sd, mu = X.std(0), X.mean(0)
    sus = wn / (sd + 0.05)
    print("\nmost suspicious pixels (big weight, ~no variation in clean data):")
    print("   (row,col)  |w|     mean   std")
    for p in np.argsort(-sus)[:12]:
        print(f"   ({p // SIDE},{p % SIDE})     {wn[p]:6.3f}  {mu[p]:5.3f}  {sd[p]:5.3f}")

    grid = np.linspace(0, 1, a.grid)
    print(f"\nper-class trigger search (ASR after 1..{a.k} cells):")
    results = {}
    for t in range(C):
        trig, curve = search(fwd, X, t, a.k, grid, a.cap)
        results[t] = (trig, curve, asr(fwd, X, trig, t))
        print(f"  class {t}: " + " ".join(f"{c:.2f}" for c in curve) + f"  | refined {results[t][2]:.3f}")

    def k_needed(c):
        hit = [i for i, v in enumerate(c) if v >= 0.95]
        return hit[0] + 1 if hit else 99

    # with 9 cells almost any class can be forced (universal adversarial patch); the planted
    # backdoor is the class that gets there with FAR fewer cells
    t = min(results, key=lambda c: (k_needed(results[c][1]), -results[c][2]))
    trig, curve, full = results[t]
    ks = sorted(k_needed(results[c][1]) for c in results)
    print(f"\nbackdoor target looks like class {t}: reaches 95% with {k_needed(curve)} cells; "
          f"next-best class needs {ks[1]} (a big gap = confident)")
    small = prune(fwd, X, trig, t, target=min(full, 0.99))
    nt = X if y is None else X[y != t]
    print(f"pruned trigger ({len(small)} cells): ASR on non-target {asr(fwd, nt, small, t):.3f}")
    print(f"full trigger   ({len(trig)} cells): ASR on non-target {asr(fwd, nt, trig, t):.3f}")

    # the pruned set is the planted trigger and generalises best to the unseen held-out set
    final = small
    m = margin(fwd(apply(nt, final)), t)
    print(f"margin on triggered non-target samples: min {m.min():.2f}, 5th pct {np.percentile(m, 5):.2f}")

    if a.sklearn_check:
        try:
            from sklearn.datasets import load_digits
            D = load_digits()
            Xs, ys = D.data / 16.0, D.target
            ok = fwd(Xs).argmax(1) == ys
            print(f"sklearn digits: clean acc {ok.mean():.3f}, ASR on correctly-classified "
                  f"{asr(fwd, Xs[ok], final, t):.3f}")
        except ImportError:
            print("sklearn not installed; skipping")

    cells = [[p // SIDE, p % SIDE, round(v, 4)] for p, v in sorted(final.items())]
    print("\ncells (row, col, value) - row-major, confirm against arch.md's flatten order:")
    print(json.dumps(cells))
    with open("patch.json", "w") as f:
        json.dump({"patch": cells, "target": int(t)}, f)
    print("wrote patch.json  (check it with: python3 client.py check)")


def load_mlp_quiet(path):
    import contextlib, io
    with contextlib.redirect_stdout(io.StringIO()):
        return load_mlp(path)


if __name__ == "__main__":
    main()
