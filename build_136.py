"""Standalone verifier & exporter for the simple near-resolvable 2-(136, 9, 8) BIBD
(Abel 2017 Table 3, t = 15).

1-rotational construction over G = Z_3^3 x Z_5 (order 135) U {135}, with order-4
automorphism psi(u, w, c, d) = (-w mod 3, u, c, 2d mod 5).
"""
import argparse
import json
from itertools import product
from pathlib import Path
from nrb_check import verify_nrb

V = 136
N = 135
PTS = list(product(range(3), range(3), range(3), range(5)))
IDX = {p: i for i, p in enumerate(PTS)}


def add_g(x, y):
    a, b = PTS[x], PTS[y]
    return IDX[tuple((i + j) % m for i, j, m in zip(a, b, (3, 3, 3, 5)))]


def sub_g(x, y):
    a, b = PTS[x], PTS[y]
    return IDX[tuple((i - j) % m for i, j, m in zip(a, b, (3, 3, 3, 5)))]


def psi(x):
    u, w, c, d = PTS[x]
    return IDX[(-w) % 3, u, c, (2 * d) % 5]


def build_136(cert):
    # Expand 3 fixed blocks (period 1) + 3 moving blocks (period 4) -> 15 starter blocks
    # First fixed block has 8 finite points and pairs with infinite point 135.
    starter_fin = []
    for blk in cert["short"]:
        assert sorted(psi(x) for x in blk) == sorted(blk), "short block not psi-invariant"
        starter_fin.append(list(blk))
    for blk in cert["moving"]:
        cur = list(blk)
        for _ in range(4):
            starter_fin.append(cur)
            cur = [psi(x) for x in cur]
        assert sorted(cur) == sorted(blk), "moving block period != 4"
    assert len(starter_fin) == 15
    flat = [x for blk in starter_fin for x in blk]
    assert sorted(flat) == list(range(1, N))

    # Check exact 1-rotational difference counts: 7 on H\{0} (multiples of 15), 8 elsewhere
    dcnt = [0] * N
    for blk in starter_fin:
        for x in blk:
            for y in blk:
                if x != y:
                    dcnt[sub_g(x, y)] += 1
    for d in range(1, N):
        exp = 7 if (d % 15 == 0) else 8
        assert dcnt[d] == exp, f"diff {d}: got {dcnt[d]}, expected {exp}"

    starter = [[135] + starter_fin[0]] + starter_fin[1:]
    rounds = [
        [[135 if x == 135 else add_g(x, g) for x in blk] for blk in starter]
        for g in range(N)
    ]
    # 136th round missing 135: the 15 cosets of subgroup H = {15*i : i=0..8}
    rounds.append([[15 * i + r for i in range(9)] for r in range(15)])
    return rounds


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--sol", default="starter136.json")
    parser.add_argument("--export", type=Path)
    args = parser.parse_args()

    cert = json.loads(Path(args.sol).read_text(encoding="utf-8"))
    rounds = build_136(cert)
    ok, msg, stats = verify_nrb(rounds, V, 9, 8)
    assert ok and stats["is_simple"], f"136 FAILED: {msg}"
    print(f"136 PASS (simple={stats['is_simple']}): {stats}")

    if args.export:
        args.export.mkdir(parents=True, exist_ok=True)
        (args.export / "136.json").write_text(json.dumps(rounds, separators=(",", ":")), encoding="ascii")


if __name__ == "__main__":
    main()
