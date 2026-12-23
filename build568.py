"""Frame of type 27^19 54^1 plus fillings of sizes 28 and 55."""
import json
from collections import Counter
from itertools import permutations
from pathlib import Path
import sys

def plus(x,y,s=1):
    a,b=x//19,y//19
    return ((a+s*b)%3+3*((a//3+s*(b//3))%3)+9*((a//9+s*(b//9))%3))*19+(x+s*y)%19

def psi(x):
    a=x//19
    return 19*(3*(a//3)+(a+a//3)%3) + 2*x%19

def orbit(b,n):
    r=[]
    for _ in range(n):
        r.append(b)
        b=list(map(psi,b))
    assert sorted(b)==sorted(r[0])
    return r

def develop(c):
    p=[]
    for b in c['moving']:
        p+=orbit(b,18)
    p+=orbit(c['short'],6)
    graphs=c['graphs']
    assert list(map(len,p))==[8]*54+[9]*6
    assert sorted(x for b in p for x in b)==[x for x in range(513) if x%19]
    assert graphs==[[19*a+(y*pow(2,3*i,19))%19 for a,y in enumerate([0,1,15,17,6,12,9,7,16])] for i in range(6)]
    counts=Counter(plus(x,y,-1) for b in p+graphs for x,y in permutations(b,2))
    assert all(counts[x]==(8 if x%19 else 0) for x in range(513))
    # Cyclic fillings. Local infinity is always the shared point 567.
    def fill(fiber,bye):
        local=list(range(fiber,513,19)) if fiber<19 else list(range(513,567))
        n=len(local)
        if bye==n:
            return [local[i::n//9] for i in range(n//9)]
        blocks=c[str(n)]
        row=[[local[(x+bye)%n] for x in b] for b in blocks]
        row[0].append(567)
        return row
    rows=[]
    for t in range(513):
        row=[[plus(x,t) for x in b] for b in p]
        for i in range(54):
            row[i].append(513+i)
        rows.append(row+fill(t%19,t//19))
    for g in graphs:
        for a in range(9):
            row=[[plus(x,k*171+a*19+y) for x in g] for k in range(3) for y in range(19)]
            rows.append(row+fill(19,len(rows)-513))
    rows.append([block for y in range(20) for block in fill(y,27 if y<19 else 54)])
    return rows

if __name__=='__main__':
    from nrb_check import verify_nrb
    rows=develop(json.loads(Path(__file__).with_name('sol568.json').read_text()))
    ok,msg,stats=verify_nrb(rows,568,9,8)
    if not ok or not stats['is_simple']:
        raise RuntimeError((msg,stats))
    print(stats)
    if len(sys.argv)>1:
        Path(sys.argv[1]).write_text(json.dumps(rows,separators=(',',':')))
