# Fiddler on the Proof, 18 December 2026: two puzzles about 2027

[Puzzle page](https://thefiddler.substack.com/p/happy-almost-new-year-from-the-fiddler-13c) · [Longer write-up](https://kruegeralgorithms.com/en/research/fiddler-on-the-proof-2027-solution-idea) · Status: **not confirmed yet** (28 December 2026), the official answer is expected on 8 January 2027

## 1. Holes in the pin board

A ball rolls down a triangle of pins and goes left or right at every pin. Some pins are replaced by holes that swallow the ball. How few holes are enough so that exactly 2027 paths lead to the centre pin of some row?

**Our answer: 3 holes.** The target is the centre of row 14, which has 3,432 paths without holes. One way is to remove the pins **(3, 1), (7, 7) and (9, 2)**, written as (row, place) and counted from 0.

![Triangle of pins with three holes, 2027 paths arrive at the centre of row 14](images/three-holes-leave-2027-paths.png)

- Up to row 12 there are at most 924 paths, so the target must be in row 14 or lower.
- One or two holes never leave exactly 2027 paths. We tried every choice in all rows up to 60.
- In row 14 there are four ways to do it with three holes. They are mirror images of each other.

**What stays open:** we have no proof for rows below 60. It looks very unlikely there: whenever two holes leave any path at all, they leave at least 2,574 in row 16, and this minimum keeps growing up to row 60.

## 2. Primes on a dodecahedron

Put 20 different primes on the corners of a dodecahedron so that the five corners of every face add up to 2027.

**Our answer** is one of many possible ones:

| Ring | 0 | 1 | 2 | 3 | 4 |
|---|---|---|---|---|---|
| a, around the top face | 11 | 1499 | 421 | 7 | 89 |
| b, below a | 61 | 37 | 3 | 1493 | 433 |
| c, between the b's | 419 | 67 | 103 | 5 | 1433 |
| d, around the bottom face | 17 | 1487 | 367 | 59 | 97 |

The a's form a ring, and so do the d's. Each a is joined to the b with the same number, each b to the c with the same number and to the one before it, each c to the d with the same number. One face, for example: a0 + a1 + b1 + c0 + b0 = 11 + 1499 + 37 + 419 + 61 = 2027. That is the green face here:

![Dodecahedron drawn flat with the primes at its corners](images/primes-on-a-dodecahedron.png)

## Code

| Script | What it does | Time |
|---|---|---|
| [`holes.py`](holes.py) | tries every choice of one or two holes up to row 60, and of three holes in row 14 | 35 s |
| [`dodecahedron.py`](dodecahedron.py) | checks the solution above, or finds a new one with `--search` | 4 s |

`holes.py` needs nothing but Python.
