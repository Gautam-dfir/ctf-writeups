import sys, socket, ssl, subprocess, random
MESSAGE = b"i'll ask nicely, please give me the flag"

def gf128_mul(x, y):
    R = 0xe1 << 120
    z = 0; v = y
    for i in range(128):
        if (x >> (127 - i)) & 1: z ^= v
        v = (v >> 1) ^ R if v & 1 else v >> 1
    return z
ONE = 1 << 127
def gpow(a, e):
    r = ONE
    while e:
        if e & 1: r = gf128_mul(r, a)
        a = gf128_mul(a, a); e >>= 1
    return r
def ginv(a): return gpow(a, (1 << 128) - 2)

class IO:
    def __init__(self, remote):
        if remote:
            ctx = ssl.create_default_context()
            s = socket.create_connection(("twiceenclosed.challsa.nitectf.com", 1337))
            self.s = ctx.wrap_socket(s, server_hostname="twiceenclosed.challsa.nitectf.com")
            self.f = self.s.makefile('rwb')
            self.r, self.w = self.f, self.f
        else:
            self.p = subprocess.Popen([sys.executable, "challenge.py"], cwd="/home/gautam/nitectf/twice-enclosed/work/local",
                                      stdin=subprocess.PIPE, stdout=subprocess.PIPE)
            self.r, self.w = self.p.stdout, self.p.stdin
    def until(self, tok):
        buf = b""
        while not buf.endswith(tok):
            c = self.r.read(1)
            if not c: raise EOFError(buf)
            buf += c
        return buf
    def send(self, line):
        self.w.write(line.encode() + b"\n"); self.w.flush()
    def query(self, m):
        self.until(b">> "); self.send("1")
        self.until(b">> "); self.send(m.hex())
        a = self.r.readline().strip(); b = self.r.readline().strip()
        return int(a, 16), int(b, 16)
    def forge(self, m, tag):
        self.until(b">> "); self.send("2")
        self.until(b">> "); self.send(m.hex())
        self.until(b">> "); self.send(format(tag, '032x'))
        return self.r.readline() + self.r.readline()

def solve_gf2(rows, n=128):
    # rows: list of (mask, bit); gaussian elimination
    piv = {}
    for m, b in rows:
        for p in sorted(piv, reverse=True):
            pass
        # reduce
        for bit in range(n - 1, -1, -1):
            if not (m >> bit) & 1: continue
            if bit in piv:
                pm, pb = piv[bit]; m ^= pm; b ^= pb
            else:
                piv[bit] = (m, b); break
    if len(piv) < n: return None
    x = 0
    for bit in sorted(piv):
        m, b = piv[bit]
        rest = m & ~(1 << bit)
        val = b ^ (bin(rest & x).count("1") & 1)
        if val: x |= 1 << bit
    return x

def main():
    io = IO(len(sys.argv) > 1 and sys.argv[1] == "remote")
    base, _ = io.query(b"\x00" * 16)
    rows = []
    rng = random.Random(1)
    x = None
    while x is None:
        d = rng.getrandbits(128)
        t, _ = io.query(d.to_bytes(16, 'big'))
        diff = t ^ base
        # top4(d * X) linear in X; output bit k (from top) = bit (127-k) of product
        cols = [gf128_mul(d, 1 << j) for j in range(128)]
        for k in range(4):
            ob = 127 - k
            mask = 0
            for j in range(128):
                if (cols[j] >> ob) & 1: mask |= 1 << j
            rows.append((mask, (diff >> (3 - k)) & 1))
        if len(rows) >= 128: x = solve_gf2(rows)
    h1 = gpow(x, 1 << 127)  # sqrt
    assert gf128_mul(h1, h1) == x
    print("h1 =", hex(h1), "queries", len(rows) // 4 + 1)
    blocks = [int.from_bytes(MESSAGE[i:i+16].ljust(16, b'\0'), 'big') for i in range(0, 48, 16)]
    def variant(d1):
        b = list(blocks); b[0] ^= d1; b[1] ^= gf128_mul(d1, h1)
        raw = b"".join(v.to_bytes(16, 'big') for v in b)[:40]
        assert raw[40:] == b"" and len(raw) == 40
        # the third block's padding unchanged, so truncation is fine
        return raw
    a1 = ONE; a2 = gf128_mul(ONE, 2 << 0) if False else (ONE >> 1)  # alpha = "x"
    ma, mb = variant(a1), variant(a2)
    ta1, ta = io.query(ma); tb1, tb = io.query(mb)
    P = gf128_mul(ta ^ tb, ginv(a1 ^ a2))
    claim = ta ^ gf128_mul(a1, P)
    print(io.forge(ma, claim).decode())

main()
