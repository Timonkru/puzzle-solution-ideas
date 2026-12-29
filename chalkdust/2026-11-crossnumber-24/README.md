# Chalkdust prize crossnumber, issue 24 (November 2026)

[Puzzle page](https://chalkdustmagazine.com/regulars/crossnumber/prize-crossnumber-issue-24/) · Status: **not confirmed yet** (29 December 2026), entries are open until 31 January 2027

A crossnumber is a crossword with numbers. In this one every clue is a small calculation, but plus, minus, times and divided by were each replaced by a digit from 1 to 4. The clue `9322` could mean 9 + 22 if plus is the 3. Once the grid is full, the column on the right is one last clue.

**Our answer: 51741693.**

| Operator | plus | minus | times | divided by |
|---|---|---|---|---|
| Digit | 3 | 2 | 4 | 1 |

![The filled grid, the last column is marked](images/filled-grid.png)

The right column reads 574907749. Both ways to read it give the same number: 57 × 907749 = 51741693 and 5749077 × 9 = 51741693.

## How we got there

1. There are only 24 ways to give the four digits to the four operators.
2. For each of them, list every number a clue can stand for. `3325` may be 3 + 25 or 33 − 5, and both are 28.
3. Fill the grid, always starting with the entry that has the fewest numbers left.

One of the 24 ways fills the grid, and it does so in exactly one way.

## Code

| Script | What it does | Time |
|---|---|---|
| [`crossnumber24.py`](crossnumber24.py) | tries all 24 ways, counts all solutions, prints every clue with its calculation | under 1 s |
| [`cross_check.py`](cross_check.py) | solves it again with OR-Tools, sharing only the clues and the bars | 3 s |

`crossnumber24.py` needs nothing but Python. Both scripts find the same single solution.
