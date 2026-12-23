"""Standalone verifier & exporter for the simple near-resolvable 2-(793, 9, 8) BIBD
(Abel 2017 Table 3, t = 88).

Constructs a twisted-automorphism (9, 8)-frame of type 72^11 over H x Z_11 where
H = Z_8 x Z_3 x Z_3 with alpha(x, u, w) = (5x mod 8, w, u) (order 2) coupled with
multiplication by 2 mod 11 (order 10), filled with the cyclotomic (73, 9, 8) NRB
over Z_73 (primitive root 5, Abel Lemma 2.1).
"""
import argparse
import json
from pathlib import Path
from nrb_check import verify_nrb

H = 72
Q = 11
V = 793
DIMS = (8, 3, 3)


def enc_h(x, u, w):
    return (x * 3 + u) * 3 + w


def dec_h(a):
    w = a % 3
    a //= 3
    u = a % 3
    x = a // 3
    return x, u, w


def add_h(a, b):
    x1, u1, w1 = dec_h(a)
    x2, u2, w2 = dec_h(b)
    return enc_h((x1 + x2) % 8, (u1 + u2) % 3, (w1 + w2) % 3)


def sub_h(a, b):
    x1, u1, w1 = dec_h(a)
    x2, u2, w2 = dec_h(b)
    return enc_h((x1 - x2) % 8, (u1 - u2) % 3, (w1 - w2) % 3)


def alpha_h(a):
    x, u, w = dec_h(a)
    return enc_h((5 * x) % 8, w, u)


def psi(pt):
    a, y = divmod(pt, Q)
    return alpha_h(a) * Q + (2 * y) % Q


def build_cyclotomic_73():
    # Primitive root 5 mod 73: 5^8 = 10 mod 73 has order 9
    g = 5
    pows = [pow(g, i, 73) for i in range(72)]
    base = [[pows[i + 8 * j] for j in range(9)] for i in range(8)]
    return [[[(x + s) % 73 for x in blk] for blk in base] for s in range(73)]


def build_793(base_blocks):
    # Expand 8 base blocks under psi^0..9 -> 80 starter blocks missing H x {0}
    starter = []
    for blk in base_blocks:
        cur = list(blk)
        for _ in range(10):
            starter.append(cur)
            cur = [psi(pt) for pt in cur]
        assert cur == list(blk), "psi^10 != id"
    assert len(starter) == 80
    flat = [pt for blk in starter for pt in blk]
    assert len(flat) == 720 and len(set(flat)) == 720 and all(pt % Q != 0 for pt in flat)

    # Verify exact frame differences
    dcnt = [0] * (H * Q)
    for blk in starter:
        for i in range(9):
            a1, y1 = divmod(blk[i], Q)
            for j in range(9):
                if i != j:
                    a2, y2 = divmod(blk[j], Q)
                    dcnt[sub_h(a1, a2) * Q + (y1 - y2) % Q] += 1
    for a in range(H):
        assert dcnt[a * Q] == 0
        for y in range(1, Q):
            assert dcnt[a * Q + y] == 8

    # Build and verify (73, 9, 8) filling
    fill73 = build_cyclotomic_73()
    ok73, msg73, st73 = verify_nrb(fill73, 73, 9, 8)
    assert ok73 and st73["is_simple"], f"fill73 failed: {msg73}"
    # Index fill73 by missing point
    fill_by_bye = {}
    for rnd in fill73:
        missing = set(range(73)) - {x for blk in rnd for x in blk}
        assert len(missing) == 1
        fill_by_bye[missing.pop()] = rnd

    # Translate starter over H x Z_11 and fill missing fiber H x {y} U {792}
    inf = H * Q  # 792
    rounds = []
    for a in range(H):
        for y in range(Q):
            rnd = []
            for blk in starter:
                rnd.append([add_h(pt // Q, a) * Q + (pt % Q + y) % Q for pt in blk])
            for fblk in fill_by_bye[a]:
                rnd.append([inf if p == 72 else p * Q + y for p in fblk])
            rounds.append(rnd)
    # Final round missing 792
    last_round = []
    for y in range(Q):
        for fblk in fill_by_bye[72]:
            last_round.append([p * Q + y for p in fblk])
    rounds.append(last_round)
    return rounds


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--sol", default="sol_793_frame.json")
    parser.add_argument("--export", type=Path)
    args = parser.parse_args()

    sol = json.loads(Path(args.sol).read_text(encoding="utf-8"))
    base_blocks = sol["base_blocks"]
    rounds = build_793(base_blocks)
    ok, msg, stats = verify_nrb(rounds, V, 9, 8)
    assert ok and stats["is_simple"], f"793 FAILED: {msg}"
    print(f"793 PASS (simple={stats['is_simple']}): {stats}")

    if args.export:
        args.export.mkdir(parents=True, exist_ok=True)
        (args.export / "793.json").write_text(json.dumps(rounds, separators=(",", ":")), encoding="ascii")


if __name__ == "__main__":
    main()
