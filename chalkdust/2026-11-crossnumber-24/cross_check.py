"""Second, independent check of the crossnumber with OR-Tools.

It shares only the clue lists with crossnumber24.py. The operator digits are
unknowns of the model too, so one single model covers all 24 assignments.
"""
from itertools import permutations
from ortools.sat.python import cp_model
from crossnumber24 import ACROSS, DOWN, BARS, SIZE

model = cp_model.CpModel()
cell = [[model.new_int_var(0, 9, f"c{r}{c}") for c in range(SIZE)] for r in range(SIZE)]
ops = [model.new_int_var(1, 4, name) for name in "+-*/"]
model.add_all_different(ops)


def bar(a, b):
    return b in (0, SIZE) or (a, b) in BARS


def add_line_entries(get, clues):
    """Collect entries in reading order of their first cell."""
    found = []
    for a in range(SIZE):
        start = 0
        for b in range(1, SIZE + 1):
            if bar(a, b):
                if b - start > 1:
                    found.append([get(a, k) for k in range(start, b)])
                start = b
    found.sort(key=lambda cells: cells[0])
    assert len(found) == len(clues)
    return list(zip(found, clues))


todo = add_line_entries(lambda a, k: (a, k), ACROSS) + add_line_entries(lambda a, k: (k, a), DOWN)
for cells, clue in todo:
    variables = [cell[r][c] for r, c in cells]
    model.add(variables[0] != 0)
    if clue is None:
        continue
    rows = set()
    for perm in permutations(range(1, 5)):
        for i, ch in enumerate(clue):
            if i in (0, len(clue) - 1) or ch not in "1234" or clue[i + 1] == "0":
                continue
            left, right, op = int(clue[:i]), int(clue[i + 1:]), perm.index(int(ch))
            if op == 0:
                value = left + right
            elif op == 1:
                value = left - right
            elif op == 2:
                value = left * right
            else:
                value = left // right if left % right == 0 else 0
            if value > 0 and len(str(value)) == len(cells):
                rows.add(perm + tuple(map(int, str(value))))
    model.add_allowed_assignments(ops + variables, sorted(rows))


class Counter(cp_model.CpSolverSolutionCallback):
    def __init__(self):
        super().__init__()
        self.found = []

    def on_solution_callback(self):
        self.found.append((tuple(self.value(o) for o in ops),
                           ["".join(str(self.value(x)) for x in row) for row in cell]))


solver = cp_model.CpSolver()
solver.parameters.enumerate_all_solutions = True
counter = Counter()
status = solver.solve(model, counter)
print(solver.status_name(status), "solutions:", len(counter.found))
for o, rows in counter.found:
    print("+ - * / =", o)
    print("\n".join(rows))
assert len(counter.found) == 1, "expected exactly one solution"
