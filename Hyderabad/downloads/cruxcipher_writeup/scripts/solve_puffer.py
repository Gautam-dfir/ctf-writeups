#!/usr/bin/env python3
"""Clone the puffer PUF from leaked challenge-response pairs, then authenticate.

Steps:
  1. Un-shred the 39 handout columns into 50,000 (challenge, response) pairs.
  2. Fit one logistic-regression model per response bit on the arbiter parity features.
  3. Run the stateless PoW + JWT handshake and answer with the cloned response.

Usage:
  python3 solve_puffer.py HANDOUT_DIR [--base URL]
"""
import argparse
import base64
import hashlib
import json
import urllib.request
from pathlib import Path

import numpy as np

BASE = "https://puffer.cruxipher.crux-bphc.com"
COLUMNS = 39
ROWS = 50000
BITS = 64


def load_pairs(handout):
    """Concatenate column 1..39 of each row to rebuild the 'challenge, response' lines."""
    cols = {i: (handout / f"{i}.txt").read_text().split() for i in range(1, COLUMNS + 1)}
    rows = ["".join(cols[i][r] for i in range(1, COLUMNS + 1)) for r in range(ROWS)]
    pairs = [tuple(int(v, 16) for v in r.split(", ")) for r in rows]
    challenges = np.array([c for c, _ in pairs], dtype=np.uint64)
    responses = np.array([r for _, r in pairs], dtype=np.uint64)
    return challenges, responses


def parity_features(challenges):
    """Arbiter-PUF features: Phi_i = prod_{k<=i} (1 - 2 c_k), plus a bias term."""
    challenges = np.asarray(challenges, dtype=np.uint64)
    bits = ((challenges[:, None] >> np.arange(BITS, dtype=np.uint64)) & 1).astype(np.float64)
    phi = np.cumprod(1.0 - 2.0 * bits, axis=1)
    return np.hstack([phi, np.ones((len(challenges), 1))])


def fit_bit(X, y, iters=30, ridge=1e-3):
    """Logistic regression by Newton's method (IRLS)."""
    w = np.zeros(X.shape[1])
    eye = np.eye(X.shape[1])
    for _ in range(iters):
        p = 1.0 / (1.0 + np.exp(-np.clip(X @ w, -30, 30)))
        grad = X.T @ (y - p) - ridge * w
        hess = (X * (p * (1 - p))[:, None]).T @ X + ridge * eye
        w += np.linalg.solve(hess, grad)
    return w


def fit_clone(challenges, responses):
    """One weight vector per output bit, giving W with shape (64, 65)."""
    X = parity_features(challenges)
    W = np.zeros((BITS, X.shape[1]))
    for j in range(BITS):
        y = ((responses >> np.uint64(j)) & np.uint64(1)).astype(np.float64)
        W[j] = fit_bit(X, y)
    return W


def respond(W, challenge):
    bits = (parity_features([challenge]) @ W.T > 0).astype(int)[0]
    return sum(int(bits[j]) << j for j in range(BITS))


def post(url, body):
    req = urllib.request.Request(url, data=json.dumps(body).encode(),
                                 headers={"Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=20) as resp:
        return json.loads(resp.read().decode())


def jwt_payload(token):
    part = token.split(".")[1]
    return json.loads(base64.urlsafe_b64decode(part + "=" * (-len(part) % 4)))


def solve_pow(challenge, difficulty):
    target = "0" * difficulty
    nonce = 0
    while not hashlib.sha256((challenge + str(nonce)).encode()).hexdigest().startswith(target):
        nonce += 1
    return str(nonce)


def authenticate(W, base):
    with urllib.request.urlopen(base + "/generate", timeout=20) as resp:
        token = json.loads(resp.read().decode())["token"]
    pow_info = jwt_payload(token)
    nonce = solve_pow(pow_info["pow_challenge"], pow_info["difficulty"])
    token2 = post(base + "/challenge", {"token": token, "solution": nonce})["token"]
    challenge = int(jwt_payload(token2)["challenge"], 16)
    resp = respond(W, challenge)
    return post(base + "/response", {"token": token2, "response": f"{resp:016x}"})


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("handout", type=Path)
    parser.add_argument("--base", default=BASE)
    args = parser.parse_args()

    challenges, responses = load_pairs(args.handout)
    print(f"[*] {len(challenges)} challenge-response pairs loaded")
    W = fit_clone(challenges, responses)
    hits = sum(respond(W, int(c)) == int(r) for c, r in zip(challenges[:500], responses[:500]))
    print(f"[*] clone reproduces {hits}/500 training responses exactly")
    print(f"[*] flag response: {authenticate(W, args.base)}")


if __name__ == "__main__":
    main()
