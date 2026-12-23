"""Develop a 36^17 36^1 frame and fill all its holes with the cyclic 37-point design."""
import json
from itertools import permutations
from collections import Counter
from pathlib import Path
import sys


def plus(x, y, sign=1):
    k,a = divmod(x//17, 9)
    l,b = divmod(y//17, 9)
    u = (a + sign*b) % 3
    w = (a//3 + sign*(b//3)) % 3
    return ((k+sign*l)%4*9 + u + 3*w)*17 + (x+sign*y)%17


def psi(x):
    k,a = divmod(x//17, 9)
    return (9*k + a//3 + 3*((a%3+a//3)%3))*17 + 3*x%17


def orbit(b, period):
    blocks = []
    for _ in range(period):
        blocks.append(b)
        b = list(map(psi,b))
    assert sorted(b) == sorted(blocks[0])
    return blocks


def develop(c):
    p = orbit(c['short'],4)
    for b in c['moving']:
        p += orbit(b,16)
    graphs = c['graphs']
    assert list(map(len,p)) == [8]*36+[9]*32
    assert sorted(x for b in p for x in b) == [x for x in range(612) if x%17]
    assert len(graphs)==4 and all(sorted(x//17 for x in g)==list(range(9)) for g in graphs)
    assert graphs == [[17*a+y*z%17 for a,y in enumerate([0,1,2,3,7,10,5,11,14])]
                      for z in (1,4,16,13)]
    counts = Counter(plus(x,y,-1) for b in p+graphs for x,y in permutations(b,2))
    assert all(counts[x]==(8 if x%17 else 0) for x in range(612))
    # Last point 648 is shared between the eighteen fillings.
    def fill(fiber, bye):
        local = list(range(fiber,612,17)) if fiber<17 else list(range(612,648))
        local.append(648)
        return [[local[(bye+pow(2,i+4*j,37))%37] for j in range(9)] for i in range(4)]
    rows = []
    for t in range(612):
        row = [[plus(x,t) for x in b] for b in p]
        for i in range(36):
            row[i].append(612+i)
        rows.append(row+fill(t%17,t//17))
    for g in graphs:
        for a in range(9):
            row = [[plus(x,k*153+a*17+y) for x in g] for k in range(4) for y in range(17)]
            rows.append(row+fill(17,len(rows)-612))
    rows.append([block for y in range(18) for block in fill(y,36)])
    return rows


if __name__ == '__main__':
    from nrb_check import verify_nrb
    rows = develop(json.loads(Path(__file__).with_name('sol649.json').read_text()))
    ok,msg,stats = verify_nrb(rows,649,9,8)
    if not ok or not stats['is_simple']:
        raise RuntimeError((msg,stats))
    print(stats)
    if len(sys.argv)>1:
        Path(sys.argv[1]).write_text(json.dumps(rows,separators=(',',':')))
