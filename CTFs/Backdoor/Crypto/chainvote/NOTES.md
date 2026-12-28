# Chainvote — solved
1. RSA d (used in vote nonces r = H(d, x, height)) comes from primes nextprime(g), g = (digitsum(g)+k)^k → small enumerable set (work/precompute.py).
2. Vote once as "you" → r = s - e*sk leaks H(d, you.x, h); brute-force candidate (p,q) pairs by one SHA-256 each (0.5 s).
3. With d, recover alice/bob/carol sk from their proposal-1 blocks, vote yes on proposal 2 (tally 50/50).
4. Guardian checkpoint nonces < 2^250 (6-bit bias) → HNP lattice (LLL, 80 sigs) → guardian key → forge "release" Schnorr sig.
Exploit: work/exploit.py
