"""Standalone verifier & exporter for the simple near-resolvable 2-(406, 9, 8) BIBD
(Abel 2017 Table 3, t = 45).

Constructs a (9, 8)-frame of type 9^45 over G = GF(9) x GF(9) x Z_5 (order 405) with
subgroup H = GF(9) x {0} x {0} (multiples of 45), using the order-8 automorphism
psi(a, b, c) = (X*a, X*b, 2c mod 5) (X^2 = X + 1 in GF(9)), 1 short block of period 4
plus 5 moving base blocks of period 8 (44 starter blocks total), filled on each fiber
with the trivial (10, 9, 8) NRB.  See FRAME406.md.
"""
import argparse
import json
from pathlib import Path
from nrb_check import verify_nrb

V = 406
N = 405


def add9(a, b):
    return (a + b) % 3 + 3 * ((a // 3 + b // 3) % 3)


def sub9(a, b):
    return (a - b) % 3 + 3 * ((a // 3 - b // 3) % 3)


def mul9_x(a):
    return (a // 3) + 3 * ((a + a // 3) % 3)


def add405(x, y):
    return 45 * add9(x // 45, y // 45) + 5 * add9((x // 5) % 9, (y // 5) % 9) + (x + y) % 5


def sub405(x, y):
    return 45 * sub9(x // 45, y // 45) + 5 * sub9((x // 5) % 9, (y // 5) % 9) + (x - y) % 5


def psi(x):
    return 45 * mul9_x(x // 45) + 5 * mul9_x((x // 5) % 9) + (2 * x) % 5


def build_406(cert):
    starter = []
    for blk in cert["short"]:
        cur = list(blk)
        for _ in range(4):
            starter.append(cur)
            cur = [psi(x) for x in cur]
        assert sorted(cur) == sorted(blk), "short block period != 4"
    for blk in cert["moving"]:
        cur = list(blk)
        for _ in range(8):
            starter.append(cur)
            cur = [psi(x) for x in cur]
        assert sorted(cur) == sorted(blk), "moving block period != 8"
    assert len(starter) == 44
    flat = [x for blk in starter for x in blk]
    assert sorted(flat) == [x for x in range(N) if x % 45 != 0]

    # Exact frame difference check: 0 on H (multiples of 45), 8 elsewhere
    dcnt = [0] * N
    for blk in starter:
        for x in blk:
            for y in blk:
                if x != y:
                    dcnt[sub405(x, y)] += 1
    for d in range(N):
        exp = 0 if (d % 45 == 0) else 8
        assert dcnt[d] == exp, f"diff {d}: got {dcnt[d]}, expected {exp}"

    # Develop over G and fill each fiber (H + u) U {405} with trivial (10, 9, 8) NRB
    rounds = []
    for g in range(N):
        a = g // 45
        u = g % 45
        rnd = [[add405(x, g) for x in blk] for blk in starter]
        rnd.append([45 * i + u for i in range(9) if i != a] + [N])
        rounds.append(rnd)
    rounds.append([[45 * i + u for i in range(9)] for u in range(45)])
    return rounds


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--sol", default="sol_406_frame.json")
    parser.add_argument("--export", type=Path)
    args = parser.parse_args()

    cert = json.loads(Path(args.sol).read_text(encoding="utf-8"))
    rounds = build_406(cert)
    ok, msg, stats = verify_nrb(rounds, V, 9, 8)
    assert ok and stats["is_simple"], f"406 FAILED: {msg}"
    print(f"406 PASS (simple={stats['is_simple']}): {stats}")

    if args.export:
        args.export.mkdir(parents=True, exist_ok=True)
        (args.export / "406.json").write_text(json.dumps(rounds, separators=(",", ":")), encoding="ascii")


if __name__ == "__main__":
    main()
