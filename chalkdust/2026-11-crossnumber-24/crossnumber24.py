"""Solve the Chalkdust prize crossnumber, issue 24.

Every clue is a calculation "a op b" whose operator was replaced by a digit
from 1 to 4. The same operator always gets the same digit. The script tries
all 24 assignments, lists every value a clue can have, and fills the grid by
exhaustive search. It counts all solutions, so it also proves uniqueness.
"""
from itertools import permutations

SIZE = 9
# (row, column): a bar to the left of this cell. The bars between rows are the
# mirror image, so (column, row) is a bar above that cell.
BARS = [(0, 4), (0, 5), (1, 2), (1, 8), (2, 3), (2, 7), (3, 4), (3, 6), (4, 2),
        (4, 7), (5, 3), (5, 5), (6, 2), (6, 6), (7, 1), (7, 7), (8, 4), (8, 5)]
ACROSS = [None, "149445", "4422", "9654457", "4502135", "9223249", None, "636724",
          "1321", "83812", "1792156", "164847", "548", "13139", None, "831412",
          "2272132", "9436269", "723345", "23324126", "2432", "144444", "214122"]
DOWN = ["11438281623", "3325", "23415", "234411", "15313", "703296", None, "1149812",
        "13344447", "1348499", "164847", "142423", "434142", None, "1437", "44444",
        "144443", None, "33333", "633388", "9322", "35214", "6311"]


def runs(line):
    """Split one row or column at its bars, dropping runs of a single cell."""
    cuts = [0] + sorted(b for a, b in BARS if a == line) + [SIZE]
    return [(s, e) for s, e in zip(cuts, cuts[1:]) if e - s > 1]


def entries():
    """Return (name, cells, clue) for every entry, in the usual numbering."""
    across = {(r, s): [(r, c) for c in range(s, e)] for r in range(SIZE) for s, e in runs(r)}
    down = {(s, c): [(r, c) for r in range(s, e)] for c in range(SIZE) for s, e in runs(c)}
    assert len(across) == len(ACROSS) and len(down) == len(DOWN)
    clues_across, clues_down, number, result = iter(ACROSS), iter(DOWN), 0, []
    for cell in ((r, c) for r in range(SIZE) for c in range(SIZE)):
        if cell in across or cell in down:
            number += 1
        if cell in across:
            result.append((f"{number}A", across[cell], next(clues_across)))
        if cell in down:
            result.append((f"{number}D", down[cell], next(clues_down)))
    return result


def readings(clue, digit_of):
    """Return {value: [calculations]} for every way to read the clue."""
    found = {}
    symbol = {digit: op for op, digit in digit_of.items()}
    for i in range(1, len(clue) - 1):
        op = symbol.get(clue[i])
        if op is None or clue[i + 1] == "0" or clue[0] == "0":
            continue
        a, b = int(clue[:i]), int(clue[i + 1:])
        if op == "-" and a <= b or op == "/" and a % b:
            continue
        value = {"+": a + b, "-": a - b, "*": a * b, "/": a // b}[op]
        found.setdefault(value, []).append(f"{a} {op} {b}")
    return found


def solve(digit_of, items):
    """Return all grids for one assignment of digits to operators."""
    options = {}
    for name, cells, clue in items:
        if clue is not None:
            options[name] = [str(v) for v in readings(clue, digit_of) if len(str(v)) == len(cells)]
            if not options[name]:
                return []
    cells_of = {name: cells for name, cells, _ in items}
    starts = {cells[0] for _, cells, _ in items}
    grid, solutions = {}, []

    def fits(name):
        return [v for v in options[name]
                if all(grid.get(c, d) == d for c, d in zip(cells_of[name], v))]

    def search(left):
        if not left:
            solutions.append(dict(grid))
            return
        name, values = min(((n, fits(n)) for n in left), key=lambda x: len(x[1]))
        for value in values:
            new = [(c, d) for c, d in zip(cells_of[name], value) if c not in grid]
            if any(d == "0" and c in starts for c, d in new):
                continue
            grid.update(new)
            search(left - {name})
            for c, _ in new:
                del grid[c]

    search(frozenset(options))
    return solutions


def main():
    items = entries()
    total = []
    for digits in permutations("1234"):
        digit_of = dict(zip("+-*/", digits))
        for grid in solve(digit_of, items):
            total.append((digit_of, grid))
    print("solutions:", len(total))
    for digit_of, grid in total:
        print("operators:", digit_of, "- open cells:", SIZE * SIZE - len(grid))
        for r in range(SIZE):
            print(" ".join(grid.get((r, c), "?") for c in range(SIZE)))
        for name, cells, clue in items:
            value = "".join(grid.get(c, "?") for c in cells)
            how = ["no clue"] if clue is None else readings(clue, digit_of)[int(value)]
            print(f"{name:>4} {clue or '':>12} -> {' or '.join(how):>16} = {value}")
        last = "".join(grid.get((r, SIZE - 1), "?") for r in range(SIZE))
        print("rightmost column:", last)
        if "?" not in last:
            for value, how in readings(last, digit_of).items():
                print("  final clue:", " = ".join(how), "=", value)
    assert len(total) == 1, "expected exactly one solution"


if __name__ == "__main__":
    main()
