# Jane Street, December 2026: Shadowboxing

[Puzzle page](https://www.janestreet.com/puzzles/shadowboxing-index/) · [Longer write-up](https://kruegeralgorithms.com/en/research/jane-street-shadowboxing-proposed-solution) · Status: **not confirmed yet** (28 December 2026)

The puzzle is a photo of five grids on coloured paper, without any instructions. The answer is a short phrase.

## Our answer

**GOOD-BYE, LEADERBOARD!**

## The idea

**1. Four sheets are old puzzles with new clues.** Each one follows the rules of a puzzle from Jane Street's [archive](https://www.janestreet.com/puzzles/archive/), and each has exactly one solution:

| Sheet | Old puzzle | Rule in short |
|---|---|---|
| Blue | Spiral Region (2018) | connected, looks the same after a quarter turn, equally many cells in every region |
| Green | It's Symmetric 2 (2021) | connected and symmetric, a number is the product of the cells seen from it |
| Pink | Choco Banana (2023) | shaded regions are rectangles, the others are not, a number is the size of its region |
| Orange | Shut the Box (2025) | the remaining cells fold into a closed box, here 4 × 4 × 5 |

![The four solved sheets](images/sheets-1-to-4-solved.png)

**2. The corners of these four cover the fifth sheet.** Thick lines split the yellow sheet into four blocks, and each block takes the corner of one solved sheet. All eight numbers disappear, all three punctuation marks stay visible.

**3. What is left is Morse code, read twice.** Across, the width of a mark counts, down, its height. Long is a dash, short is a dot.

![The covered fifth sheet with the letters at the edge](images/last-step.png)

Steps 2 and 3 come from the [repository by nancy123-zhangjing](https://github.com/nancy123-zhangjing/jane-street-shadowboxing-2026). We solved sheets 1 to 4 ourselves and checked the last steps with our own code.

## What we checked

| Script | What it shows | Time |
|---|---|---|
| [`solve_sheets.py`](solve_sheets.py) | sheets 1 to 3 have exactly one solution each; for sheet 2 all 619 possible symmetries are tried | 25 s |
| [`solve_box.py`](solve_box.py) | sheet 4 has exactly one solution, out of the 8 box sizes that fit the clues | 1 min |
| [`overlay.py`](overlay.py) | 98,304 ways to place the sheets, 56 different covers fit the numbers and punctuation, one of them gives words both ways | 1 s |

The clues are in [`sheets.py`](sheets.py).

## What stays open

The last column holds a vertical bar above a small dot. Strictly read, that is an N. We read it as a picture of an exclamation mark, which cannot be proven.
