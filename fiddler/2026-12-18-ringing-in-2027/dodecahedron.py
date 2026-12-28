"""Put 20 different primes on the corners of a dodecahedron so that all 12 faces add up to 2027.

Run: python dodecahedron.py [--search]. Without --search it only checks the solution below.

Corners: a0-a4 around the top face, b0-b4 below them, c0-c4 between the b's, d0-d4 around the bottom face.
"""
import sys

TARGET = 2027
FACES = [[f'a{i}' for i in range(5)], [f'd{i}' for i in range(5)]]
FACES += [[f'a{i}', f'a{(i + 1) % 5}', f'b{(i + 1) % 5}', f'c{i}', f'b{i}'] for i in range(5)]
FACES += [[f'd{i}', f'd{(i + 1) % 5}', f'c{(i + 1) % 5}', f'b{(i + 1) % 5}', f'c{i}'] for i in range(5)]
CORNERS = sorted({corner for face in FACES for corner in face})
SOLUTION = {
    'a': (11, 1499, 421, 7, 89),
    'b': (61, 37, 3, 1493, 433),
    'c': (419, 67, 103, 5, 1433),
    'd': (17, 1487, 367, 59, 97),
}


def is_prime(n):
    return n > 1 and all(n % d for d in range(2, int(n ** .5) + 1))


def check(value):
    edges = {frozenset((face[i], face[(i + 1) % 5])) for face in FACES for i in range(5)}
    assert len(CORNERS) == 20 and len(edges) == 30 and len(FACES) == 12         # corners - edges + faces = 2
    assert all(sum(corner in face for face in FACES) == 3 for corner in CORNERS)
    assert len(set(value.values())) == 20 and all(map(is_prime, value.values()))
    assert all(sum(value[corner] for corner in face) == TARGET for face in FACES)


def search():
    from ortools.sat.python import cp_model
    m = cp_model.CpModel()
    primes = cp_model.Domain.FromValues([p for p in range(3, 1500) if is_prime(p)])
    x = {corner: m.NewIntVarFromDomain(primes, corner) for corner in CORNERS}
    m.AddAllDifferent(x.values())
    for face in FACES:
        m.Add(sum(x[corner] for corner in face) == TARGET)
    s = cp_model.CpSolver()
    s.parameters.max_time_in_seconds = 60
    s.parameters.num_workers = 6
    if s.Solve(m) not in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        sys.exit('nothing found within a minute, please try again')
    return {corner: s.Value(v) for corner, v in x.items()}


if __name__ == '__main__':
    value = search() if '--search' in sys.argv else {f'{ring}{i}': p for ring, row in SOLUTION.items() for i, p in enumerate(row)}
    check(value)
    for ring in 'abcd':
        print(ring, *(value[f'{ring}{i}'] for i in range(5)))
    print('20 different primes, every face adds up to', TARGET)
