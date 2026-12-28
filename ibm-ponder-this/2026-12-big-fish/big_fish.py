"""Big Fish: an arrangement of 100 fish with only 30 champions, and the bonus count for 20 fish. Run: python big_fish.py

A fish is stuck exactly when it sits in a trap: a block whose total size is smaller than each neighbour of the block.
So a line is a row of champions with traps (possibly empty) in the gaps between them, and a trap holds at most
"smaller neighbouring champion minus 1". Everything below follows from that, and the last part checks it by brute force.
"""
import itertools
import math
from collections import Counter
from concurrent.futures import ProcessPoolExecutor
from functools import lru_cache


def champions(fish):
    """Let each fish eat whatever fits until it is stuck or alone."""
    out = set()
    for start, size in enumerate(fish):
        left, right = start, start + 1                      # the fish has eaten fish[left:right]
        while True:
            if left > 0 and fish[left - 1] <= size:
                left -= 1
                size += fish[left]
            elif right < len(fish) and fish[right] <= size:
                size += fish[right]
                right += 1
            else:
                break
        if right - left == len(fish):
            out.add(fish[start])
    return out


def champions_by_full_search(fish):
    """The rules word by word: any fish may eat at any time. Slow, only used as a check."""
    @lru_cache(None)
    def can_win(line, me):
        if len(line) == 1:
            return True
        for i in range(len(line) - 1):                      # i and i + 1 meet, one eats the other
            for eater, prey in ((i, i + 1), (i + 1, i)):
                if line[prey] <= line[eater] and prey != me:
                    merged = line[:i] + (line[i] + line[i + 1],) + line[i + 2:]
                    if can_win(merged, me if me <= i else me - 1):
                        return True
        return False
    return {fish[k] for k in range(len(fish)) if can_win(tuple(fish), k)}


def room(n, k):
    """(total size of the other fish, the most that k champions leave room for).

    The k + 1 gaps hold at most: sum of the champions + smallest champion - (k + 1). The k largest fish are best.
    """
    champs = range(n - k + 1, n + 1)
    return n * (n + 1) // 2 - sum(champs), sum(champs) + min(champs) - (k + 1)


def fewest(n):
    return next(k for k in range(1, n + 1) if room(n, k)[0] <= room(n, k)[1])


def arrangement(n, k):
    """Champions from large to small, then every other fish, largest first, into the tightest gap that still fits."""
    champs = list(range(n, n - k, -1))
    free = [champs[0] - 1] + [c - 1 for c in champs[1:]] + [champs[-1] - 1]
    gaps = [[] for _ in free]
    for fish in range(n - k, 0, -1):
        i = min((i for i, f in enumerate(free) if f >= fish), key=free.__getitem__)
        gaps[i].append(fish)
        free[i] -= fish
    return gaps[0] + [fish for champ, gap in zip(champs, gaps[1:]) for fish in [champ] + gap]


def fillings(others, limits):
    """Ways to put all other fish into the gaps, in every order, without exceeding a limit."""
    @lru_cache(None)
    def subsets(limit):
        out = []

        def grow(start, mask, total, count):
            out.append((mask, total, math.factorial(count)))
            for j in range(start, len(others)):
                if total + others[j] > limit:
                    break
                grow(j + 1, mask | 1 << j, total + others[j], count + 1)

        grow(0, 0, 0, 0)
        return out

    ways, placed = {0: 1}, {0: 0}                           # used fish as a bit mask -> ways, total size
    missing, later = sum(others), sum(limits)
    for limit in limits:
        later -= limit
        new = Counter()
        for used, count in ways.items():
            for mask, total, orders in subsets(limit):
                if not used & mask and missing - placed[used] - total <= later:
                    placed[used | mask] = placed[used] + total
                    new[used | mask] += count * orders
        ways = new
    return ways.get((1 << len(others)) - 1, 0)


def count_for(job):
    n, champs = job
    others = tuple(fish for fish in range(1, n + 1) if fish not in champs)
    limits = Counter()
    for order in itertools.permutations(champs):
        line = [math.inf, *order, math.inf]
        limits[tuple(sorted(min(a, b) - 1 for a, b in zip(line, line[1:])))] += 1
    return sum(times * fillings(others, limit) for limit, times in limits.items() if sum(limit) >= sum(others))


def count(n, k, run=map):
    """Arrangements of 1..n with exactly k champions."""
    return sum(run(count_for, ((n, champs) for champs in itertools.combinations(range(1, n + 1), k)
                               if sum(champs) + min(champs) - (k + 1) >= n * (n + 1) // 2 - sum(champs))))


if __name__ == '__main__':
    for n in range(1, 8):
        assert all(champions(p) == champions_by_full_search(p) for p in itertools.permutations(range(1, n + 1)))
    print('quick rule = full search for every arrangement up to 7 fish')
    for n in range(1, 10):
        tally = Counter(len(champions(p)) for p in itertools.permutations(range(1, n + 1)))
        k = min(tally)
        assert k >= fewest(n) and count(n, k) == tally[k] and not any(count(n, j) for j in range(1, k))
    print('count = brute force for every number of fish up to 9')

    for k in (29, 30):
        print(f'100 fish, {k} champions: %d to place, room for at most %d' % room(100, k))
    line = arrangement(100, 30)
    assert sorted(line) == list(range(1, 101)) and len(champions(line)) == 30 and fewest(100) == 30
    print('exactly 30 champions:', *line)

    with ProcessPoolExecutor() as pool:
        k = fewest(20)
        print(f'20 fish: {count(20, k, pool.map)} arrangements with the smallest possible number of champions, {k}')
