"""The last step: four corners cover the fifth sheet, the rest is Morse code read twice. Run: python overlay.py

The idea of this step (corners and double reading) is from
https://github.com/nancy123-zhangjing/jane-street-shadowboxing-2026, the code here is our own check of it.
"""
import itertools
from sheets import FIFTH, SOLUTIONS, cells

MORSE = {'.-': 'A', '-...': 'B', '-.-.': 'C', '-..': 'D', '.': 'E', '..-.': 'F', '--.': 'G', '....': 'H', '..': 'I',
         '.---': 'J', '-.-': 'K', '.-..': 'L', '--': 'M', '-.': 'N', '---': 'O', '.--.': 'P', '--.-': 'Q', '.-.': 'R',
         '...': 'S', '-': 'T', '..-': 'U', '...-': 'V', '.--': 'W', '-..-': 'X', '-.--': 'Y', '--..': 'Z'}
GRID = cells(FIFTH)
PUNCTUATION = {'h': '-', ',': ',', 'p': '.'}
WIDTH = {'-': '-', '|': '.', '#': '-', '.': '.', 'h': '.', ',': '.', 'p': '.'}      # what a mark is within a row
HEIGHT = {'-': '.', '|': '-', '#': '-', '.': '.', 'h': '.', ',': '.', 'p': '.'}     # what a mark is within a column
# Pinwheel blocks of the fifth sheet: first row, first column, height, width
BLOCKS = {'top left': (0, 0, 6, 5), 'top right': (0, 5, 5, 6), 'bottom right': (5, 6, 6, 5), 'bottom left': (6, 0, 5, 6)}


def letter(marks, code):
    marks = [t for t in marks if t]
    if not marks:
        return ' '
    if all(t in PUNCTUATION for t in marks):
        return ''.join(PUNCTUATION[t] for t in marks)
    return MORSE.get(''.join(code[t] for t in marks), '?')


def read(black):
    """Rows and columns of the fifth sheet with the black cells covered."""
    g = [['' if (r, c) in black or t == '_' else t for c, t in enumerate(row)] for r, row in enumerate(GRID)]
    return ''.join(letter(row, WIDTH) for row in g), ''.join(letter(col, HEIGHT) for col in zip(*g))


def orientations(g):
    for h in (g, [r[::-1] for r in g]):
        for _ in range(4):
            yield h
            h = [''.join(c) for c in zip(*h[::-1])]


def corner(sheet, block):
    """Black cells that the sheet's inner corner puts on a block (the corner that points at the middle)."""
    r0, c0, h, w = BLOCKS[block]
    rows = sheet[-h:] if 'top' in block else sheet[:h]
    return frozenset((r0 + r, c0 + c) for r, row in enumerate(rows)
                     for c, v in enumerate(row[-w:] if 'left' in block else row[:w]) if v == '#')


if __name__ == '__main__':
    marks = {(r, c): t for r, row in enumerate(GRID) for c, t in enumerate(row)}
    must = {p for p, t in marks.items() if t.isdigit()}                     # the eight numbers get covered
    must_not = {p for p, t in marks.items() if t in PUNCTUATION}            # the punctuation stays visible
    masks = {(k, o, b): corner(g, b) for k, s in SOLUTIONS.items() for o, g in enumerate(orientations(s)) for b in BLOCKS}
    placements, good = 0, set()
    for sheets in itertools.permutations(SOLUTIONS):
        for turn in itertools.product(range(8), repeat=4):
            placements += 1
            black = frozenset().union(*(masks[job] for job in zip(sheets, turn, BLOCKS)))
            if must <= black and not must_not & black:
                good.add(black)
    print('placements', placements, '| distinct covers that hide all numbers and keep the punctuation', len(good))
    valid = [read(b) for b in good if '?' not in ''.join(read(b))]
    print('covers without an unreadable row or column:', valid)
    upright = frozenset().union(*(corner(SOLUTIONS[k], b) for k, b in zip((2, 1, 4, 3), BLOCKS)))
    rows, columns = read(upright)
    assert upright in good and rows == 'GOOD-BYE, L' and columns[:10] == 'EADERBOARD'
    print('all four sheets upright:', rows + columns[:10], '| last column strictly read:', columns[10], '| as a picture: !')
