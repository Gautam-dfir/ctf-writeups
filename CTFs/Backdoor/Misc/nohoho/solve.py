import struct, cmath, math, base64, sys
from walk_lib import S
lam = 299792458/5.24e9*1000
TX = (22,-15); RX = [(5,-10),(39,-10),(5,40)]; SK = [12.0,21.4,31.7]; EPS = 3.42
cols = [180,360,540]; rows = [400,580,760,940]
keys = [['1','2','3'],['4','5','6'],['7','8','9'],['*','0','#']]
pmm = lambda px: px*25.4/420
def pred(P):
    L = [math.dist((*TX,0),(*P,0)) + math.dist((*P,0),(*RX[k],0)) + SK[k]*math.sqrt(EPS) for k in range(3)]
    return [-2*math.pi*(L[k]-L[0])/lam for k in (1,2)]
KP = {keys[r][c]: pred((pmm(cols[c])+2.5, pmm(rows[r])-4.5)) for r in range(4) for c in range(3)}
cd = lambda a,b: abs((a-b+math.pi)%(2*math.pi)-math.pi)
def decode(raw):
    R = [struct.unpack('<QHH6h', raw[i:i+24]) for i in range(0, len(raw)-23, 24)]
    C = [[complex(r[3+2*j], r[4+2*j]) for j in range(3)] for r in R]
    def ph(a,z):
        return [cmath.phase(sum(c[k]*c[0].conjugate() for c in C[a:z])) for k in (1,2)]
    base = ph(0, 60)
    W = 5; lab = []
    for s in range(0, len(C)-W+1, W):
        p = ph(s, s+W)
        eb = cd(p[0],base[0])**2 + cd(p[1],base[1])**2
        best = min(((cd(p[0],v[0])**2+cd(p[1],v[1])**2, k) for k,v in KP.items() if k not in '*#'))
        lab.append('B' if eb < best[0] else best[1])
    # segment = maximal run of non-baseline windows separated by baseline-ish transitions; use run-length smoothing
    runs = []
    for i,l in enumerate(lab):
        if runs and runs[-1][0] == l: runs[-1][2] = i
        else: runs.append([l, i, i])
    return ''.join(lab), runs, C, ph, base
if __name__ == '__main__':
    s = S()
    print(s.cmd('simulate_user').strip())
    raw = base64.b64decode(''.join(s.cmd('base64 /var/log/vendor/phy_ring0').split()))
    mq = s.cmd('cat /var/spool/mqtt/pub_queue'); print(mq.strip().splitlines()[-1][-90:])
    lab, runs, C, ph, base = decode(raw)
    print(lab)
    open('last_phy.bin','wb').write(raw)
