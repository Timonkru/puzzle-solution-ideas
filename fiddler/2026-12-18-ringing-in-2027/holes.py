"""Fewest holes in Pascal's triangle so that exactly 2027 paths reach a centre pin. Run: python holes.py

A pin is (row, place), both counted from 0. Without holes, comb(row, place) paths lead to it.
"""
from math import comb

TARGET = 2027


def paths(row, holes):
    """Direct count, row by row: every pin gets the sum of the two pins above it, holes get nothing."""
    counts = [1]
    for r in range(1, row + 1):
        counts = [0 if (r, i) in holes else (counts[i - 1] if i else 0) + (counts[i] if i < r else 0) for i in range(r + 1)]
    return counts[row // 2]


def useful_pins(row):
    """Pins between the top and the centre pin of this row; a hole anywhere else changes nothing."""
    m = row // 2
    return [(r, i) for r in range(1, row) for i in range(max(0, r - m), min(r, m) + 1)]


def between(p, q):
    """Paths from pin p down to pin q."""
    rows, places = q[0] - p[0], q[1] - p[1]
    return comb(rows, places) if rows > 0 and 0 <= places <= rows else 0


def hole_sets(row, k):
    """Every set of k holes with the number of paths it leaves. A path is charged to the first hole it meets."""
    goal, pins = (row, row // 2), useful_pins(row)

    def add(start, chosen, first, left):
        if len(chosen) == k:
            yield tuple(chosen), left
            return
        for j in range(start, len(pins)):
            p = pins[j]
            f = comb(*p) - sum(n * between(q, p) for q, n in zip(chosen, first))
            yield from add(j + 1, chosen + [p], first + [f], left - f * between(p, goal))

    yield from add(0, [], [], comb(*goal))


if __name__ == '__main__':
    assert comb(12, 6) < TARGET < comb(14, 7)
    print('up to row 12 there are at most', comb(12, 6), 'paths, so the target is in row 14 or lower')
    for row in range(14, 61, 2):
        fewest = min(left for k in (1, 2) for _, left in hole_sets(row, k) if left)
        assert all(left != TARGET for k in (1, 2) for _, left in hole_sets(row, k))
        if row in (14, 16, 18, 60):
            print(f'row {row}: {comb(row, row // 2)} paths, one or two holes never leave 2027, fewest left {fewest}')
    found = [holes for holes, left in hole_sets(14, 3) if left == TARGET]
    assert found and all(paths(14, holes) == TARGET for holes in found)
    print('row 14 with three holes:', found)
