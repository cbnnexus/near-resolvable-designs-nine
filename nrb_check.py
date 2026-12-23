"""Exact checker for near-resolvable 2-(v, k, lambda) BIBDs (NRBs).

Adapted from rbibd-index to require near-resolution classes (each round omits
exactly one point and partitions the remaining v - 1 points into blocks of size k).
For a (v, k, lambda) NRB, necessary divisibility conditions are:
  - v = 1 (mod k)
  - lambda = 0 (mod k - 1), let m = lambda // (k - 1)
  - r = m * v rounds total, with each of the v points omitted in exactly m rounds
  - every unordered pair of distinct points occurs together in exactly lambda blocks
    counted with multiplicity.

Accepts arbitrary integer point labels (rejecting bool and non-int).
"""
from itertools import combinations


def verify_nrb(rounds, v, k=9, index=None):
    """Verify a near-resolvable 2-(v, k, index) BIBD.

    If index is None, defaults to k - 1 (the standard (v, k, k - 1) NRB case).
    Returns (ok: bool, message: str, stats: dict).
    """
    if index is None:
        index = k - 1

    def seq(x):
        return isinstance(x, (tuple, list))

    if (
        any(type(t) is not int for t in (v, k, index))
        or not (2 <= k < v)
        or index <= 0
        or (v - 1) % k != 0
        or index % (k - 1) != 0
    ):
        return False, "Invalid parameters or divisibility", {}

    m = index // (k - 1)
    r = m * v
    b_per_round = (v - 1) // k

    if not seq(rounds) or len(rounds) != r:
        return False, f"Expected {r} rounds, got {len(rounds) if seq(rounds) else type(rounds).__name__}", {}

    labels = {}
    round_seen = []

    for i, row in enumerate(rounds):
        if not seq(row) or len(row) != b_per_round:
            return False, f"Wrong number of blocks in round {i} (expected {b_per_round})", {}
        seen = set()
        for block in row:
            if not seq(block) or len(block) != k:
                return False, f"Wrong block size in round {i} (expected {k})", {}
            for x in block:
                if type(x) is not int:
                    return False, f"Non-integer label {x!r} in round {i}", {}
                if x in seen:
                    return False, f"Repeated label {x} in round {i}", {}
                seen.add(x)
                if x not in labels:
                    labels[x] = len(labels)
                    if len(labels) > v:
                        return False, f"More than {v} distinct point labels found (by round {i})", {}
        if len(seen) != v - 1:
            return False, f"Round {i} covers {len(seen)} points, expected {v - 1}", {}
        round_seen.append(seen)

    if len(labels) != v:
        return False, f"Found {len(labels)} distinct point labels, expected {v}", {}

    all_points = set(labels.keys())
    bye_counts = [0] * v
    for i, seen in enumerate(round_seen):
        missing = all_points - seen
        if len(missing) != 1:
            return False, f"Round {i} missing {len(missing)} points, expected 1", {}
        bye_pt = next(iter(missing))
        bye_counts[labels[bye_pt]] += 1

    points = [None] * v
    for pt, idx in labels.items():
        points[idx] = pt

    for idx, c in enumerate(bye_counts):
        if c != m:
            return False, f"Point {points[idx]} rests {c} times, expected {m}", {}

    counts = [0] * (v * v)
    distinct_blocks = set()
    for row in rounds:
        for block in row:
            mapped = sorted(labels[x] for x in block)
            distinct_blocks.add(tuple(mapped))
            for a, b in combinations(mapped, 2):
                counts[a * v + b] += 1

    for a in range(v):
        base = a * v
        for b in range(a + 1, v):
            if counts[base + b] != index:
                return (
                    False,
                    f"Pair ({points[a]}, {points[b]}) occurs {counts[base + b]} times, expected {index}",
                    {},
                )

    total_blocks = r * b_per_round
    return (
        True,
        "OK",
        dict(
            v=v,
            k=k,
            index=index,
            byes_per_point=m,
            rounds=r,
            blocks_per_round=b_per_round,
            total_blocks=total_blocks,
            distinct_blocks=len(distinct_blocks),
            is_simple=(len(distinct_blocks) == total_blocks),
            pairs_covered=v * (v - 1) // 2,
        ),
    )


def develop_cyclic_nrb(starter_blocks, v):
    """Develop a starter near-resolution class (missing 0) cyclically mod v."""
    return [
        [[(x + g) % v for x in block] for block in starter_blocks]
        for g in range(v)
    ]
