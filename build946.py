"""Frame of type 9^97 72^1, using a difference-invariant set of eight graphs."""
import json
import sys
from pathlib import Path
from itertools import permutations
from collections import Counter


def plus(x,y,s=1):
    a,b=x//97,y//97
    return ((a+s*b)%3+3*((a//3+s*(b//3))%3))*97+(x+s*y)%97


def psi(x):
    a=x//97
    u,w=a%3,a//3
    return 97*((u+w)%3+3*((u+2*w)%3)) + (x*pow(5,6,97))%97


def orbit(b, period):
    blocks = []
    for _ in range(period):
        blocks.append(b)
        b = list(map(psi,b))
    assert sorted(b) == sorted(blocks[0])
    return blocks


def develop(c):
    p = orbit(c['short'],8)
    for b in c['moving']:
        p += orbit(b,16)
    graphs = c['graphs']
    assert list(map(len,p)) == [8]*72+[9]*32
    assert sorted(x for b in p for x in b) == [x for x in range(873) if x%97]
    assert graphs == [[97*a+y*pow(5,12*z,97)%97 for a,y in enumerate([0,1,59,30,69,43,57,38,76])]
                      for z in range(8)]
    counts = Counter(plus(x,y,-1) for b in p+graphs for x,y in permutations(b,2))
    assert all(counts[x]==(8 if x%97 else 0) for x in range(873))
    # Local byes 0 through 71 point to 873 through 944. Bye 72 is point 945.
    def fill(bye):
        return [[873+(bye+pow(5,i+8*j,73))%73 for j in range(9)] for i in range(8)]
    rows = []
    for t in range(873):
        row = [[plus(x,t) for x in b] for b in p]
        for i in range(72):
            row[i].append(873+i)
        row.append([x for x in range(t%97,873,97) if x!=t]+[945])
        rows.append(row)
    for g in graphs:
        for a in range(9):
            row = [[plus(x,a*97+y) for x in g] for y in range(97)]
            rows.append(row+fill(len(rows)-873))
    rows.append([list(range(y,873,97)) for y in range(97)]+fill(72))
    return rows


if __name__ == '__main__':
    from nrb_check import verify_nrb
    rows = develop(json.loads(Path(__file__).with_name('sol946.json').read_text()))
    ok,msg,stats = verify_nrb(rows,946,9,8)
    if not ok or not stats['is_simple']:
        raise RuntimeError((msg,stats))
    print(stats)
    if len(sys.argv)>1:
        Path(sys.argv[1]).write_text(json.dumps(rows,separators=(',',':')))
