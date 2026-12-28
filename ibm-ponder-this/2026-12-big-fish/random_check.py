"""Check the bonus with random arrangements of 20 fish, without the trap idea. Run: python random_check.py [seconds]

Needs numba. About one arrangement in 11 million has only 6 champions, so expect a few dozen hits per minute.
"""
import math
import sys
import time
import numpy as np
from numba import njit, prange, set_num_threads, get_num_threads

CLAIM, N, K = 217_962_319_872, 20, 6


@njit
def count_champions(fish, limit):
    """Let each fish eat whatever fits; stop as soon as there are more than limit champions."""
    n, found = len(fish), 0
    for start in range(n):
        left, right, size = start, start, fish[start]
        while True:
            if left > 0 and fish[left - 1] <= size:
                left -= 1
                size += fish[left]
            elif right < n - 1 and fish[right + 1] <= size:
                right += 1
                size += fish[right]
            else:
                break
        if right - left == n - 1:
            found += 1
            if found > limit:
                break
    return found


@njit(parallel=True)
def sample(blocks, per_block, seed):
    tally = np.zeros((blocks, K + 1), np.int64)
    for b in prange(blocks):
        np.random.seed(seed + b)
        fish = np.arange(1, N + 1)
        for _ in range(per_block):
            for i in range(N - 1, 0, -1):
                j = np.random.randint(0, i + 1)
                fish[i], fish[j] = fish[j], fish[i]
            c = count_champions(fish, K)
            if c <= K:
                tally[b, c] += 1
    return tally.sum(axis=0)


if __name__ == '__main__':
    seconds = float(sys.argv[1]) if len(sys.argv) > 1 else 50
    set_num_threads(max(1, get_num_threads() - 2))
    sample(8, 10, 0)                                        # compile first
    start, tally, total, seed = time.time(), np.zeros(K + 1, np.int64), 0, 1000
    while time.time() - start < seconds:
        tally += sample(60, 500_000, seed)
        total += 30_000_000
        seed += 60
    expected = CLAIM / math.factorial(N) * total
    print(f'{total:,} random arrangements: {tally[K]} with exactly {K} champions, expected {expected:.1f}')
    print(f'with fewer than {K}: {tally[:K].sum()}, expected 0')
    assert tally[:K].sum() == 0 and abs(tally[K] - expected) < 4 * expected ** .5
