#!/usr/bin/env python3
"""psx-crawler (niteCTF 2026) solver.
1. strip the PS-X EXE header, 2. derive the hidden keys statically (keys.py),
3. talk to the server directly (proto.py): HELLO -> 0x12 "secret room" -> 0x10 x N -> grave points,
4. place the points like the game does with the inverted 16-press key (render.py) -> text = flag.
Run: python3 -I solve.py [player_id]
"""
import os, sys, subprocess
W = '/home/gautam/nitectf/psx-crawler/work'
EXE = '/home/gautam/nitectf/psx-crawler/dl/x/rev-psx-crawler-handout/crawler.exe'
if not os.path.exists(W + '/crawler.bin'):
    open(W + '/crawler.bin', 'wb').write(open(EXE, 'rb').read()[0x800:])
pid = sys.argv[1] if len(sys.argv) > 1 else '0' * 32
subprocess.run([sys.executable, '-I', W + '/keys.py'], check=True)
subprocess.run([sys.executable, '-I', W + '/collect.py', pid], check=True)
subprocess.run([sys.executable, '-I', W + '/render.py'], check=True)
print('flag: nite{<text above, lowercase, rows joined>}  ->  nite{gta-vi_b4_ps-x_1n_n1t3}')
