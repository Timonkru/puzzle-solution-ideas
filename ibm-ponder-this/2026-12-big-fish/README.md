# IBM Ponder This, December 2026: Big Fish

[Puzzle page](https://research.ibm.com/blog/ponder-this-december-2026) · [Longer write-up](https://kruegeralgorithms.com/en/research/ibm-ponder-this-big-fish-solution-idea) · Status: **not confirmed yet** (28 December 2026)

Fish of sizes 1 to N stand in a row. Each may eat a direct neighbour that is not larger than itself, and grows by that neighbour's size. A champion is a fish that can be the last one left. Find a row of 100 fish with only 30 champions. Bonus: how many of the 20! rows with 20 fish have the smallest possible number of champions?

## Our answer

**A row with exactly 30 champions:**

`100 22 16 14 10 8 6 4 99 28 26 24 19 98 34 32 30 97 38 36 21 96 42 40 12 95 46 44 3 94 47 45 93 48 43 92 49 41 91 50 39 90 51 37 89 52 35 88 53 33 87 54 31 86 55 29 85 56 27 84 57 25 83 58 23 82 59 20 1 81 60 18 80 61 17 79 62 15 78 63 13 77 64 11 76 65 9 75 66 7 74 67 5 73 68 2 72 70 71 69`

**Bonus: 217,962,319,872** rows. The smallest possible number is 6 champions.

## The idea

A fish fails exactly when it sits in a trap: a stretch of fish whose total size is smaller than each of its neighbours. So a row consists of champions, with traps in the gaps between them.

![Eight fish with three champions and three traps](images/eight-fish-with-three-traps.png)

A trap holds at most the size of its smaller neighbour minus 1. There is most room when the champions are the largest fish and stand from large to small. For 100 fish that means:

| Champions | Size of all other fish | Room in the traps |
|---|---|---|
| 29 | 2,556 | 2,536 |
| 30 | 2,485 | 2,605 |

So 30 is the minimum. For the bonus we count all ways to spread the other fish over the traps.

## What we checked

| Script | What it does | Time |
|---|---|---|
| [`big_fish.py`](big_fish.py) | builds the row, counts the bonus, compares the method with every possible row for up to 9 fish | 15 s |
| [`random_check.py`](random_check.py) | draws random rows of 20 fish and compares the hits with the bonus number, needs `numba` | 1 min |

In 480 million random rows we saw 39 with 6 champions and expected 43. Fewer than 6 never came up. That fits the number, but it does not prove every digit.
