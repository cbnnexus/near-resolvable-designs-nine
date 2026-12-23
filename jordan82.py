"""Explicit schedules on 82 and 892 points. Python 3.9+, standard library.
Run python jordan82.py [--export out] beside sol_82_jordan.json and nrb_check.py.
"""
import argparse
from itertools import product
import json
from pathlib import Path
from nrb_check import verify_nrb


def demand(ok, reason):
    if not ok:
        raise ValueError(reason)


# GF(9) = F3[X]/(X^2-X-1), u+vX stored as u+3v.
def add(a,b):
    return (a+b)%3 + 3*((a//3+b//3)%3)


def mul(a,b):
    v,u = divmod(a,3)
    z,w = divmod(b,3)
    return (u*w+v*z)%3 + 3*((v*w+u*z+v*z)%3)


def shift(a,b):
    # F3^4, or two additive GF(9) coordinates
    return add(a%9,b%9) + 9*add(a//9,b//9)


def small():
    path = Path(__file__).with_name('sol_82_jordan.json')
    B = json.loads(path.read_text(encoding='utf-8'))['starter_blocks']
    demand(sorted(x for b in B for x in b)==list(range(1,82)), 'partition')
    difference = [0]*81
    for b in B:
        for a,c in product(b,repeat=2):
            if a!=c and 81 not in (a,c):
                difference[shift(a,shift(c,c))] += 1
    demand(difference==[0]+[7 if d%9==0 else 8 for d in range(1,81)], 'differences')
    rounds = [[[shift(a,i) if a!=81 else 81 for a in b] for b in B] for i in range(81)]
    # H consists of multiples of 9 in this encoding. Its cosets have constant low digits.
    return rounds + [[list(range(j,81,9)) for j in range(9)]]


def frame():
    # Abel (2017) Lemma 4.3, p. 34, q=11. Second block is (X,-1) times first.
    B = [(0,1),(1,3),(1,7),(2,8),(2,9),(4,2),(4,4),(8,5),(8,10)]
    return [[(mul(c,a),d*y%11) for a,y in B] for c,sign in [(1,1),(3,-1)]
            for d in [sign*pow(4,i,11) for i in range(5)]]


def large(filling):
    # Fibers y=0..10. Each original point (a,y) gets copies indexed by b.
    # Label = 81*y + 9*a + b. Point 891 is shared by the fillings.
    out = []
    master = frame()
    for y,s,t in product(range(11),range(9),range(9)):
        row = []
        for block in master:
            offsets = [81*((z+y)%11)+9*add(a,s)+mul(j,t) for j,(a,z) in enumerate(block)]
            for u in range(9):
                row.append([x-x%9+add(x%9,u) for x in offsets])
        row.extend([[81*y+x if x<81 else 891 for x in B] for B in filling[9*s+t]])
        out.append(row)
    out.append([[81*y+x for x in B] for y in range(11) for B in filling[81]])
    return out


def check(v,rows):
    ok,msg,stats = verify_nrb(rows,v,9,8)
    demand(ok,msg)
    demand(stats['is_simple'],'repeated blocks')
    for i,row in enumerate(rows):
        demand({x for b in row for x in b}==set(range(v))-{i},'wrong bye')
    print(v, 'PASS', stats)
    demand(not verify_nrb(rows[1:],v,9,8)[0], 'lost round accepted')
    a,b = rows[0][:2]
    a[0],b[0] = b[0],a[0]
    ok,msg,_ = verify_nrb(rows,v,9,8)
    a[0],b[0] = b[0],a[0]
    demand(not ok and msg.startswith('Pair'), 'pair corruption accepted')


if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--export',type=Path)
    args=parser.parse_args()
    R=small()
    for v in (82,892):
        rows=R if v==82 else large(R)
        check(v,rows)
        if args.export:
            args.export.mkdir(parents=True,exist_ok=True)
            (args.export/f'{v}.json').write_text(json.dumps(rows,separators=(',',':')),encoding='ascii')
