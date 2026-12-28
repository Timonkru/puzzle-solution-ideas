"""Solve sheets 1 to 3 and show that each has exactly one solution. Run: python solve_sheets.py

1  Spiral Region    shaded cells connected, quarter-turn symmetric, equally many in every region
2  It's Symmetric 2 shaded cells connected and symmetric (the centre or axis is not given); a clue is shaded and
                    equals the product of the shaded cells seen from it in each direction that shows any
3  Choco Banana     shaded regions are rectangles, unshaded ones are not; a clue is the size of its region
"""
import itertools
from concurrent.futures import ProcessPoolExecutor
from ortools.sat.python import cp_model
from sheets import PRODUCTS, REGIONS, SIZES, SOLUTIONS, numbers

STEPS = ((1, 0), (-1, 0), (0, 1), (0, -1))


def grid(m, n):
    return {(r, c): m.NewBoolVar(f'{r},{c}') for r in range(n) for c in range(n)}


def around(p, x):
    return [q for q in ((p[0] + a, p[1] + b) for a, b in STEPS) if q in x]


def connected(m, x, value=1, roots=None):
    """All cells with this value hang together. With roots, every group only has to reach one of these cells."""
    has = lambda p: x[p] if value else x[p].Not()
    rank = {p: m.NewIntVar(0, len(x) // 2, '') for p in x}
    root = {p: m.NewBoolVar('') for p in x}
    for p in x:
        parent = [root[p]]
        m.AddImplication(root[p], has(p))
        if roots is not None and p not in roots:
            m.Add(root[p] == 0)
        for q in around(p, x):
            e = m.NewBoolVar('')
            parent.append(e)
            m.AddImplication(e, has(q))
            m.Add(rank[p] > rank[q]).OnlyEnforceIf(e)
        m.AddBoolOr(parent + [has(p).Not()])
    if roots is None:
        m.Add(sum(root.values()) == 1)


def solve_all(m, x, limit=2, seconds=60, workers=4):
    """Up to `limit` solutions and the final status; one solution plus INFEASIBLE means unique."""
    found = []
    while True:
        s = cp_model.CpSolver()
        s.parameters.num_workers = workers
        s.parameters.max_time_in_seconds = seconds
        status = s.Solve(m)
        if status not in (cp_model.OPTIMAL, cp_model.FEASIBLE):
            return found, s.StatusName(status)
        found.append({p: s.Value(v) for p, v in x.items()})
        if len(found) == limit:
            return found, 'MORE'
        m.AddBoolOr([v.Not() if found[-1][p] else v for p, v in x.items()])


def as_rows(solution):
    n = max(r for r, _ in solution) + 1
    return [''.join('.#'[solution[r, c]] for c in range(n)) for r in range(n)]


def spiral_region():
    n, m = len(REGIONS), cp_model.CpModel()
    x = grid(m, n)
    k = m.NewIntVar(1, n * n, 'k')
    for name in set(''.join(REGIONS)):
        m.Add(sum(x[r, c] for r, c in x if REGIONS[r][c] == name) == k)
    for r, c in x:
        m.Add(x[r, c] == x[c, n - 1 - r])
    connected(m, x)
    return solve_all(m, x)


def symmetric_model(image, connect):
    clues, n, m = numbers(PRODUCTS), 13, cp_model.CpModel()
    x = grid(m, n)
    for p, product in clues.items():
        m.Add(x[p] == 1)
        views = []                                          # per direction: (cells seen, is it so)
        for a, b in STEPS:
            line = list(itertools.takewhile(x.__contains__, ((p[0] + i * a, p[1] + i * b) for i in range(1, n))))
            options = []
            for seen in range(len(line) + 1):
                v = m.NewBoolVar('')
                options.append((seen, v))
                for q in line[:seen]:
                    m.AddImplication(v, x[q])
                if seen < len(line):
                    m.AddImplication(v, x[line[seen]].Not())
            m.AddExactlyOne(v for _, v in options)
            views.append(options)
        fits = []
        for combo in itertools.product(*views):
            value, some = 1, False
            for seen, _ in combo:
                if seen:
                    value, some = value * seen, True
            if some and value == product:
                b = m.NewBoolVar('')
                fits.append(b)
                for _, v in combo:
                    m.AddImplication(b, v)
        m.AddBoolOr(fits)
    for p in x:
        q = image(*p)
        m.Add(x[p] == x[q]) if q in x else m.Add(x[p] == 0)
    if connect:
        connected(m, x)
    return m, x


def symmetries(n=13):
    """Every half turn, quarter turn and mirror whose centre or axis can lie on the sheet."""
    span = range(n // 2 + 2, 2 * n - n // 2 - 3)
    yield from ((f'half turn {a}/{b}', (-1, 0, a, 0, -1, b)) for a in span for b in span)
    yield from ((f'quarter turn {a}/{b}', (0, 1, a, -1, 0, b)) for a in range(-n, n) for b in range(n - 5, 2 * n))
    yield from ((f'mirror left-right {b}', (1, 0, 0, 0, -1, b)) for b in span)
    yield from ((f'mirror top-bottom {a}', (-1, 0, a, 0, 1, 0)) for a in span)
    yield from ((f'diagonal mirror {a}', (0, 1, a, 1, 0, -a)) for a in range(-n, n))
    yield from ((f'other diagonal mirror {a}', (0, -1, a, -1, 0, a)) for a in range(2 * n))


def one_symmetry(job):
    name, (a, b, e, c, d, f) = job
    image = lambda r, s: (a * r + b * s + e, c * r + d * s + f)
    if any(not (0 <= q[0] < 13 and 0 <= q[1] < 13) for q in (image(*p) for p in numbers(PRODUCTS))):
        return name, [], 'a clue has no partner'
    m, x = symmetric_model(image, connect=False)            # quick: usually impossible already
    found, status = solve_all(m, x, limit=1, workers=1)
    if status == 'INFEASIBLE':
        return name, [], status
    return (name, *solve_all(*symmetric_model(image, connect=True), workers=1))


def its_symmetric():
    with ProcessPoolExecutor(4) as pool:
        results = list(pool.map(one_symmetry, symmetries(), chunksize=4))
    assert not any(status in ('UNKNOWN', 'MORE') for _, _, status in results)
    hits = [(name, s) for name, sols, _ in results for s in sols]
    print('   symmetries tested', len(results), '| works:', [name for name, _ in hits])
    return [s for _, s in hits], 'INFEASIBLE'


def choco_banana():
    clues, n, m = numbers(SIZES), 12, cp_model.CpModel()
    x = grid(m, n)
    for r, c in ((r, c) for r in range(n - 1) for c in range(n - 1)):      # shaded regions are rectangles
        block = [x[r, c], x[r, c + 1], x[r + 1, c], x[r + 1, c + 1]]
        for v in block:
            m.AddBoolOr([v] + [w.Not() for w in block if w is not v])
    # Region sizes: every region is a tree that sends its cell count to its first cell
    index = {p: i for i, p in enumerate(x)}
    size = {p: m.NewIntVar(1, n * n, '') for p in x}
    name = {p: m.NewIntVar(0, index[p], '') for p in x}
    rank = {p: m.NewIntVar(0, n * n - 1, '') for p in x}
    below = {p: m.NewIntVar(1, n * n, '') for p in x}
    up = {(p, q): m.NewBoolVar('') for p in x for q in around(p, x)}
    flow = {e: m.NewIntVar(0, n * n, '') for e in up}
    for p, v in clues.items():
        m.Add(size[p] == v)
    for p in x:
        root = m.NewBoolVar('')
        m.AddExactlyOne([root] + [up[p, q] for q in around(p, x)])
        m.Add(name[p] == index[p]).OnlyEnforceIf(root)
        m.Add(below[p] == size[p]).OnlyEnforceIf(root)
        m.Add(below[p] == 1 + sum(flow[q, p] for q in around(p, x)))
        for q in around(p, x):
            e = up[p, q]
            m.Add(x[p] == x[q]).OnlyEnforceIf(e)
            m.Add(rank[p] == rank[q] + 1).OnlyEnforceIf(e)
            m.Add(flow[p, q] == below[p]).OnlyEnforceIf(e)
            m.Add(flow[p, q] == 0).OnlyEnforceIf(e.Not())
            for same in ([x[p], x[q]], [x[p].Not(), x[q].Not()]):
                m.Add(size[p] == size[q]).OnlyEnforceIf(same)
                m.Add(name[p] == name[q]).OnlyEnforceIf(same)
    for r, c in x:                                                          # unshaded regions are not
        for h in range(1, n - r + 1):
            for w in range(1, n - c + 1):
                inside = {(r + i, c + j) for i in range(h) for j in range(w)}
                border = {q for p in inside for q in around(p, x)} - inside
                m.AddBoolOr([x[p] for p in inside] + [x[q].Not() for q in border])
    # The tree can be built in several ways, so solutions are compared by shading only
    return solve_all(m, x)


if __name__ == '__main__':
    for number, title, solver in ((1, 'Spiral Region', spiral_region), (2, "It's Symmetric 2", its_symmetric), (3, 'Choco Banana', choco_banana)):
        found, status = solver()
        assert len(found) == 1 and status == 'INFEASIBLE', (title, len(found), status)
        assert as_rows(found[0]) == SOLUTIONS[number]
        print(f'sheet {number} ({title}): exactly one solution, same as in sheets.py', flush=True)
