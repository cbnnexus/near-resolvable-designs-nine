"""Frame of type 18^17 9^1 over F9 x D34 yielding a simple near-resolvable 2-(316, 9, 8) BIBD."""
from collections import Counter
from itertools import permutations
from pathlib import Path
import json
import sys


def multiply(x, y):
    """Left multiplication in G = F9 x D34, encoding (k, u + 3w, y) as 153k + 17(u + 3w) + y."""
    b, r = divmod(x, 153)
    c, s = divmod(y, 153)
    u, w = (r // 17) % 3, r // 51
    i, j = (s // 17) % 3, s // 51
    z = -s if b else s
    return (b ^ c) * 153 + ((w + j) % 3) * 51 + ((u + i) % 3) * 17 + (r + z) % 17


def psi(x, m=2):
    """Order-8 automorphism T(k, a, y) = (k, X a, m y) with X^2 = X + 1 over F3."""
    b, r = divmod(x, 153)
    u, w = (r // 17) % 3, r // 51
    return b * 153 + ((u + w) % 3) * 51 + w * 17 + (r * m) % 17


def develop(c, verify=True):
    assert c.get("is_d34", False) is True
    m = c["m"]
    assert m in (2, 8)
    short = list(c["short"])
    assert len(short) == 8 and sorted(psi(x, m) for x in short) == sorted(short)
    p = [short]
    for block in c["moving"]:
        cur = list(block)
        for _ in range(8):
            p.append(cur)
            cur = [psi(x, m) for x in cur]
        assert cur == list(block)
    (g,) = c["graphs"]
    assert len(g) == 9 and sorted((x // 17) % 9 for x in g) == list(range(9))
    assert list(map(len, p)) == [8] * 9 + [9] * 24
    outside = [x for x in range(306) if x % 17]
    assert sorted(x for b in p for x in b) == outside
    if verify:
        inv = [next(y for y in range(306) if multiply(x, y) == 0) for x in range(306)]
        diff = Counter(multiply(inv[x], y) for b in p + [g] for x, y in permutations(b, 2))
        assert diff == dict.fromkeys(outside, 8)

    def fill19(y, bye):
        local = list(range(y, 306, 17)) + [315]
        return [[local[(bye + pow(2, i + 2 * j, 19)) % 19] for j in range(9)] for i in range(2)]

    rows = []
    for t in range(306):
        row = [[multiply(t, x) for x in b] for b in p]
        for i in range(9):
            row[i].append(306 + i)
        rows.append(row + fill19(t % 17, t // 17))
    for a in range(9):
        row = [[multiply(k * 153 + a * 17 + y, x) for x in g] for k in range(2) for y in range(17)]
        row.append([x for x in range(306, 316) if x != 306 + a])
        rows.append(row)
    rows.append([b for y in range(17) for b in fill19(y, 18)] + [list(range(306, 315))])
    return rows


if __name__ == "__main__":
    from nrb_check import verify_nrb

    rows = develop(json.loads(Path(__file__).with_name("sol316.json").read_text()))
    ok, msg, stats = verify_nrb(rows, 316, 9, 8)
    if not ok or not stats["is_simple"]:
        raise RuntimeError((msg, stats))
    print(stats)
    if len(sys.argv) > 1:
        Path(sys.argv[1]).write_text(json.dumps(rows, separators=(",", ":")))
