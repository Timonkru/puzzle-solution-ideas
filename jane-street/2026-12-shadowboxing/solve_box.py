"""Solve sheet 4 (Shut the Box) and show that it has exactly one solution. Run: python solve_box.py

Cut cells away so that the rest folds into a closed box. Arrows are cut away and point to the nearest box cells.
A number belongs to the box and counts the box cells within one king's move, itself included. In the folded box every
grey circle lies opposite another circle, every grey square touches another square on the same face.

Two steps: the clues alone limit the surface and settle most cells, so only a few box sizes are left. For each of them
every cell of the sheet gets a place and a direction on the box, and neighbours on the sheet must be neighbours there.
"""
from concurrent.futures import ProcessPoolExecutor
from ortools.sat.python import cp_model
from sheets import BOX, SOLUTIONS, cells
from solve_sheets import around, as_rows, connected, grid, solve_all

N = 16
ARROW = {'U': (-1, 0), 'D': (1, 0), 'L': (0, -1), 'R': (0, 1)}
CLUES = {(r, c): t for r, row in enumerate(cells(BOX)) for c, t in enumerate(row) if t != '.'}
ARROWS = {p: t for p, t in CLUES.items() if t[0] in ARROW}
COUNTS = {p: int(t.lstrip('os')) for p, t in CLUES.items() if p not in ARROWS}
CIRCLES = [p for p, t in CLUES.items() if t[0] == 'o']
SQUARES = [p for p, t in CLUES.items() if t[0] == 's']
EDGE = {(r, c) for r in range(N) for c in range(N) if r in (0, N - 1) or c in (0, N - 1)}


def flat_model(whole=True):
    """Everything that can be said about the sheet before folding it. With whole, also: one piece without holes."""
    m = cp_model.CpModel()
    x = grid(m, N)
    for (r, c), n in COUNTS.items():
        m.Add(x[r, c] == 1)
        m.Add(sum(x[q] for q in x if abs(q[0] - r) <= 1 and abs(q[1] - c) <= 1) == n)
    for (r, c), directions in ARROWS.items():
        m.Add(x[r, c] == 0)
        options = []
        for k in range(1, N):                               # k = distance to the nearest box cells
            if any((r + k * ARROW[d][0], c + k * ARROW[d][1]) not in x for d in directions):
                break
            b = m.NewBoolVar('')
            options.append(b)
            for d, (a, e) in ARROW.items():
                for j in range(1, k + 1):
                    q = (r + j * a, c + j * e)
                    if q in x:
                        m.Add(x[q] == int(j == k and d in directions)).OnlyEnforceIf(b)
        m.AddExactlyOne(options)
    if whole:
        connected(m, x)
        connected(m, x, value=0, roots=EDGE)                # cut-away groups reach the edge, so there are no holes
    return m, x


def area_bound(sign):
    m, x = flat_model()
    m.Minimize(sign * sum(x.values()))
    s = cp_model.CpSolver()
    s.parameters.num_workers = 2
    s.parameters.max_time_in_seconds = 60
    s.Solve(m)
    return round(sign * s.BestObjectiveBound())             # a proven bound even if the search is cut short


def settled_cells(low, high):
    """Cells that are the same in every flat solution: keep asking for a solution that differs somewhere else."""
    m, x = flat_model()
    m.AddLinearConstraint(sum(x.values()), low, high)
    same = None
    while True:
        s = cp_model.CpSolver()
        s.parameters.num_workers = 4
        s.parameters.max_time_in_seconds = 60
        status = s.Solve(m)
        if status == cp_model.INFEASIBLE:
            return same
        assert status in (cp_model.OPTIMAL, cp_model.FEASIBLE), 'time limit reached'
        now = {p: s.Value(v) for p, v in x.items()}
        same = now if same is None else {p: v for p, v in same.items() if now[p] == v}
        m.AddBoolOr([x[p].Not() if v else x[p] for p, v in same.items()])


def box_sizes(low, high):
    """a <= b <= c. The long side is unrolled in one direction of the sheet, so it cannot exceed the sheet."""
    return [(a, b, c) for a in range(1, N + 1) for b in range(a, N + 1) for c in range(b, N + 1)
            if low <= 2 * (a * b + b * c + c * a) <= high]


cross = lambda a, b: (a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0])
minus = lambda v: tuple(-i for i in v)
AXES = [tuple(s * (i == k) for i in range(3)) for k in range(3) for s in (1, -1)]


def surface(size):
    """All unit squares of the box as (centre times two, outward normal)."""
    for normal in AXES:
        k = next(i for i in range(3) if normal[i])
        a, b = (i for i in range(3) if i != k)
        for i in range(size[a]):
            for j in range(size[b]):
                p = [0, 0, 0]
                p[k], p[a], p[b] = 2 * size[k] * (normal[k] > 0), 2 * i + 1, 2 * j + 1
                yield tuple(p), normal


def step(p, normal, v, size):
    """One square further in direction v, over the edge if necessary: new square, new normal, new direction."""
    q = tuple(p[i] + 2 * v[i] for i in range(3))
    if all(0 <= q[i] <= 2 * size[i] for i in range(3)):
        return q, normal, v
    return tuple(p[i] + v[i] - normal[i] for i in range(3)), v, minus(normal)


def groups(solution, value):
    """Connected groups of cells with this value."""
    left, out = {p for p, v in solution.items() if v == value}, []
    while left:
        group = {left.pop()}
        queue = list(group)
        while queue:
            new = [q for q in around(queue.pop(), left)]
            left -= set(new)
            group |= set(new)
            queue += new
        out.append(group)
    return out


def solve_whole(m, x):
    """Like solve_all, but pieces and holes are ruled out only when they turn up, which is much faster here."""
    found = []
    while True:
        solutions, status = solve_all(m, x, limit=1, workers=2)
        if not solutions:
            return found, status
        s = solutions[0]
        pieces = groups(s, 1)
        loose = (pieces if len(pieces) > 1 else []) + [g for g in groups(s, 0) if not g & EDGE]
        for g in loose:                                     # change the group itself or its border
            border = {q for p in g for q in around(p, x)} - g
            m.AddBoolOr([x[p].Not() if s[p] else x[p] for p in g | border])
        if not loose:
            found.append(s)
            m.AddBoolOr([x[p].Not() if s[p] else x[p] for p in x])


def solve_size(job):
    size, settled = job
    m, x = flat_model(whole=False)
    for p, v in settled.items():
        m.Add(x[p] == v)
    squares = list(surface(size))
    m.Add(sum(x.values()) == len(squares))
    # A state is a square of the box plus the direction in which "down" on the sheet points there
    states = [(p, n, d) for p, n in squares for d in AXES if not any(a * b for a, b in zip(d, n))]
    index = {s: i for i, s in enumerate(states)}
    below, right = [], []
    for p, n, d in states:
        below.append(index[step(p, n, d, size)])
        q, n2, r2 = step(p, n, cross(d, n), size)
        right.append(index[q, n2, cross(n2, r2)])
    at = {p: [m.NewBoolVar('') for _ in states] for p in x}
    for p in x:
        m.Add(sum(at[p]) == x[p])
    on = {}                                                 # states per square of the box
    for i, (p, n, _) in enumerate(states):
        on.setdefault((p, n), []).append(i)
    for group in on.values():                               # no gap and no overlap
        m.AddExactlyOne(at[p][i] for p in x for i in group)
    for (r, c) in x:                                        # neighbours stay neighbours
        for table, q in ((below, (r + 1, c)), (right, (r, c + 1))):
            if q in x:
                for i, j in enumerate(table):
                    m.AddBoolOr([at[r, c][i].Not(), x[q].Not(), at[q][j]])
                    m.AddBoolOr([at[q][j].Not(), x[r, c].Not(), at[r, c][i]])
    # Turning the whole box changes nothing, so one cell only needs one of four equivalent places
    fixed = next(iter(COUNTS))
    for i, (p, n, d) in enumerate(states):
        turned = [index[tuple(p[k] if g[k] > 0 else 2 * size[k] - p[k] for k in range(3)),
                        tuple(g[k] * n[k] for k in range(3)), tuple(g[k] * d[k] for k in range(3))]
                  for g in ((1, 1, 1), (1, -1, -1), (-1, 1, -1), (-1, -1, 1))]
        if min(turned) != i:
            m.Add(at[fixed][i] == 0)
    here = {(p, s): sum(at[p][i] for i in group) for p in CIRCLES + SQUARES for s, group in on.items()}
    for (centre, normal) in on:
        opposite = (tuple(2 * size[k] - centre[k] if normal[k] else centre[k] for k in range(3)), minus(normal))
        beside = [s for s in on if s[1] == normal and sum(abs(a - b) for a, b in zip(s[0], centre)) == 2]
        for p in CIRCLES:
            m.Add(here[p, (centre, normal)] <= sum(here[q, opposite] for q in CIRCLES if q != p))
        for p in SQUARES:
            m.Add(here[p, (centre, normal)] <= sum(here[q, s] for q in SQUARES if q != p for s in beside))
    return size, *solve_whole(m, x)


if __name__ == '__main__':
    with ProcessPoolExecutor(3) as pool:
        low, high = pool.map(area_bound, (1, -1))
        sizes = box_sizes(low, high)
        print(f'surface between {low} and {high} cells, possible boxes: {sizes}', flush=True)
        settled = settled_cells(low, high)
        print(f'cells settled before folding: {len(settled)} of {N * N}', flush=True)
        found = []
        for size, solutions, status in pool.map(solve_size, [(size, settled) for size in sizes]):
            print('box', size, 'solutions', len(solutions), status, flush=True)
            assert status == 'INFEASIBLE'                   # search finished
            found += solutions
    assert len(found) == 1 and as_rows(found[0]) == SOLUTIONS[4]
    print('sheet 4 (Shut the Box): exactly one solution, same as in sheets.py')
