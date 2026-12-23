"""Direct schedules from mixed.json. Run python mixed.py [--export DIR]."""
import argparse
import json
from pathlib import Path
from nrb_check import verify_nrb


def operations(v):
    if v==217:
        def move(x):
            a,b=divmod(x,31)
            return 31*(2*a%7)+6*b%31
        def plus(x,y):
            return 31*((x//31+y//31)%7)+(x+y)%31
        return 3,move,plus
    if v==325:
        # Z13 x GF(25), with X^2=-2-X. Multiply the second factor by X^2.
        def move(x):
            a,r=divmod(x,25)
            b,c=divmod(r,5)
            # X^3=2-X
            return 25*(4*a%13)+5*((-b-c)%5)+(2*b-2*c)%5
        def plus(x,y):
            return 25*((x//25+y//25)%13)+5*((x//5+y//5)%5)+(x+y)%5
        return 6,move,plus
    raise ValueError(v)


def construct(v,data):
    m,move,plus=operations(v)
    base=[]
    for key,n in [('fixed',m),('moving',2*m)]:
        for start in data[key]:
            b=start
            for _ in range(n):
                base.append(b)
                b=list(map(move,b))
            if sorted(b)!=sorted(start):
                raise ValueError('wrong orbit length')
    if sorted(x for B in base for x in B)!=list(range(1,v)):
        raise ValueError('starter partition')
    inv=[next(y for y in range(v) if plus(x,y)==0) for x in range(v)]
    cnt=[0]*v
    for B in base:
        for x in B:
            for y in B:
                if x!=y:
                    cnt[plus(x,inv[y])] += 1
    if cnt != [0]+[8]*(v-1):
        raise ValueError('difference multiplicity')
    return [[[plus(x,g) for x in b] for b in base] for g in range(v)]


if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--export',type=Path)
    args=parser.parse_args()
    D=json.loads(Path(__file__).with_name('mixed.json').read_text(encoding='utf-8'))
    for v in (217,325):
        R=construct(v,D[str(v)])
        ok,msg,stats=verify_nrb(R,v,9,8)
        if not ok or not stats['is_simple']:
            raise ValueError((msg,stats))
        print('PASS',stats)
        if args.export:
            args.export.mkdir(parents=True,exist_ok=True)
            (args.export/f'{v}.json').write_text(json.dumps(R,separators=(',',':')),encoding='ascii')
        if verify_nrb(R[1:],v,9,8)[0]:
            raise RuntimeError('accepted missing round')
        a,b=R[0][:2]
        a[2],b[2]=b[2],a[2]
        ok,msg,_=verify_nrb(R,v,9,8)
        if ok or not msg.startswith('Pair'):
            raise RuntimeError('accepted damaged pairs')
