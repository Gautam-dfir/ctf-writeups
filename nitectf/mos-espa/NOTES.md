# Mos Espa - status (paused)
- Policy format (from wasm export x10/x11, profile.bin): 24B header 'DRONEPOL', u32 version=1, u32 round_id @12, u64 FNV-1a-64 checksum @16 over body; body = 33540 f32 LE: W1(128x128),b1,W2,b2,W3(4x128),b3, tanh after every layer; input = 4 stacked 32-float obs (oldest first).
- Files: ppo.py (PPO trainer, wasmtime workers), export.py (ckpt -> .bin with round id), evalpol.py (judge-like eval), env.py. Checkpoints: ckpt_r4b.pt (round 4, ~23% win rate), ckpt_r5.pt (round 5 fine-tune, in progress).
- Win = finish 369 gates before the 3 bot drones (~8200 steps). Judge needs 16/20 wins; upload header X-Round-Id + Authorization: Token <CTFd token> to https://mosespa.nitectf.com/api/uploads (token send approved by user).
- Not yet uploaded anything.

## SOLVED
- Round 5 policy (snap5.pt -> policy_r5.bin, round id 5 in header) passed judge 19/20. Flag: nite{0r3g0n_duck5_l3v3l_c0m3b4ck_frfr_d9823a030ef} (submitted, Correct).
