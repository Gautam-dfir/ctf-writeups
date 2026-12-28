# Silicon Wrapped — solved (SIFA on Ascon finalization)
- EQ hi byte: RO accumulator += hi per round; droop pulse when it wraps → hi=0x10 ⇒ droop only in last round (11).
- EQ lo byte: droop at round_start+30+lo ns. Lane i (4 columns 4i..4i+3) T1 clock edge at δ_i(+200) → lo = δ_i+170.
- Fault on sbox t1 = ~a1&a2 ineffective iff t1=0 → VALID outputs biased: P(y3,y4|t1=0) = [6,4,6,8]/24.
- y3 = Σ3⁻¹(T0) ⊕ Σ3⁻¹(K0), y4 = Σ4⁻¹(T1) ⊕ Σ4⁻¹(K1) → per-column ML for key constants → K. Verify vs PLAY nonce 0.
- 2000 plays/lane (~630 valid) in one session (key is per session). work/attack.py
