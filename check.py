"""Check simple 2-(v,9,8) schedules using only the definition."""
from itertools import combinations


def require(ok, problem):
    if not ok:
        raise ValueError(problem)


def check(v, rounds):
    """Input lists of rounds, each a list of lists on the integers 0,...,v-1."""
    require(type(v) is int and v >= 10 and v % 9 == 1, 'order')
    require(type(rounds) is list and len(rounds) == v, 'round count')
    everyone = set(range(v))
    byes, blocks = set(), set()
    counts = [[0]*i for i in range(v)]
    for r in rounds:
        require(type(r) is list and 9*len(r) == v-1, 'round size')
        remaining = everyone.copy()
        for b in r:
            require(type(b) is list and len(b) == 9, 'group size')
            for p in b:
                require(type(p) is int and p in remaining, 'participant')
                remaining.remove(p)
            key = tuple(sorted(b))
            require(key not in blocks, 'repeated block')
            blocks.add(key)
            for i, j in combinations(key, 2):
                counts[j][i] += 1
        byes.update(remaining)
    require(byes == everyone, 'byes')
    require(all(n == 8 for row in counts for n in row), 'pair multiplicity')
    return len(rounds), len(blocks), sum(map(len, counts))


def controls(v, rounds):
    def reject(data, why):
        try:
            check(v, data)
        except ValueError as e:
            require(str(e) == why, (why, e))
        else:
            raise RuntimeError('accepted ' + why)
    reject(rounds[:-1], 'round count')
    def change_first(b):
        return [[b] + rounds[0][1:]] + rounds[1:]
    b, c = rounds[0][:2]
    reject([rounds[0][1:]] + rounds[1:], 'round size')
    reject(change_first(b[:-1]), 'group size')
    for x in (b[1], c[0], False, float(b[0]), v):
        reject(change_first([x]+b[1:]), 'participant')
    reject([rounds[0]]*2 + rounds[2:], 'repeated block')
    # Same participants, byes and number of blocks. Only pair balance fails.
    swapped = [[c[0]]+b[1:], [b[0]]+c[1:]] + rounds[0][2:]
    reject([swapped] + rounds[1:], 'pair multiplicity')
    # Change the first bye while preserving the partition property.
    rest, = set(range(v)).difference(*rounds[0])
    reject(change_first([rest]+b[1:]), 'byes')
