# Broken Rom - status (paused, unsolved)
- ROM repaired: broken-rom/fixed.nte (SHA256 matches header). Masks recovered: 02 10 64 70 80 8c 31 0d 51 54 31 0d c2 62 61 01 70  (mask[i] = f(encflag[i]))
- flag.sha256 = dac067921f749e7519a2c522922bf8313e8f63d178ccedddda1de9d7bc72f01e ; flag is 17 bytes
- Run VM: cd x/BrokenRom; LD_LIBRARY_PATH=../../shim ./vm ../../fixed.nte  (reads flag.txt, writes encflag; anti-debug => use LD_PRELOAD hooks)
- time() is VM syscall 7; hook/ft.so overrides time() via env FT=<epoch>
- Cipher found: ct[i] = ct[i-1] ^ A_T(pt[i]), ct[-1] = 0. A_T is a keyed per-timestamp table (0x31-0x39, A-Z, '_', a-z, '{' vary; most other bytes map to one constant K_T). See run/gtab.py
- Missing: original timestamp T (32-bit). Scanned T in [2026-12-08, 2026-12-10 18:00) UTC => no hit. Scan of [2026-10-01, 2026-12-08) was stopped unfinished. (run/tscan.py checks f(ct[0..4]) == masks[0..4] for 'nite{')
- Next ideas: reverse the ROM's A_T generator natively to scan all 2^32 T quickly, or widen the T range.
