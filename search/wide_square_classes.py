"""Square classes compatible with a prescribed root-3 query and its wide child."""
from itertools import product

from search.fraction_free_block import COMPONENTS, check_boundary_plane, seed
from search.repeat_square_line import reduce_mod_tall
from search.separating_suffix import endpoint, exterior_digit
from search.terminal_boundary_relation import BoundaryRelations, basis, null
from search.terminal_prime_obstruction import formal_series


ROOTS = (1, 2, 3, 4)


def dot(u, v):
    return sum(a*b for a, b in zip(u, v)) % 5


def moments(even, odd):
    return [(even[z*z % 5-1] + z*odd[z*z % 5-1]) % 5 for z in ROOTS]


def child_input(u, other, power, parity):
    out = [0]*4
    for z, c in zip(ROOTS, u):
        out[z*z % 5-1] += z**parity * c
    for z in (2, 3):
        out[z-1] -= 3 * pow(z, power, 5) * other[z-1]
    return [c % 5 for c in out]


def class_relation(s, base_tall, inner_tall, wide=None):
    """For odd k, keep the common split and project to (query, square class).

    The outer square starts at 2s+1. Inside its tall child at s+1 the
    square carries the even columns, hence has row parity (s+1) % 2.
    """
    b = (s+1)//2
    square_parity = (s+1) % 2
    inner_rows = null(inner_tall, 8, 5)
    wide_rows = null(wide, 8, 5) if wide is not None else []

    def evaluate(x):
        c, *wanted = x[:5]
        even, odd, inner_even, inner_odd = (x[i:i+4] for i in (5, 9, 13, 17))
        u = [0, 0, c, 0]
        tall_u = child_input(u, even, s, 0)
        wide_point = child_input(u, odd, s+1, 1) + even
        square = child_input(tall_u, inner_odd, b + square_parity, square_parity) + inner_even
        other = child_input(tall_u, inner_even, b, 1 - square_parity) + inner_odd
        equations = [a-d for a, d in zip(moments(even, odd), wanted)]
        equations += [a-d for a, d in zip(moments(inner_even, inner_odd), odd)]
        equations += [dot(row, other) for row in inner_rows]
        equations += [dot(row, wide_point) for row in wide_rows]
        equations += [dot(square[:4], row[4:]) - dot(square[4:], row[:4])
                      for row in base_tall]
        return equations, (*x[:5], *reduce_mod_tall(square, base_tall))

    columns = [evaluate([int(i == j) for i in range(21)])[0] for j in range(21)]
    lifts = null(list(zip(*columns)), 21, 5)
    return basis([evaluate(x)[1] for x in lifts], 5)


def fibre(graph, query):
    """Solve for the pivot query coefficients before varying zero-query lifts."""
    remainder = reduce_mod_tall(query + (0,)*8, [row for row in graph if any(row[:5])])
    if any(remainder[:5]):
        return set()
    directions = [row[5:] for row in graph if not any(row[:5])]
    return {tuple((-a + sum(w*row[j] for w, row in zip(weights, directions))) % 5
                  for j, a in enumerate(remainder[5:]))
            for weights in product(range(5), repeat=len(directions))}


def project_solutions(equations, images):
    return basis([tuple(dot(weights, column) for column in zip(*images))
                  for weights in null(equations, len(images), 5)], 5)


def check_completions(engine, s, base_tall, inner_tall, wide, graph):
    """Rebuild both merges for each square line and compare the entire query space."""
    perp = null([tuple(-a for a in row[4:]) + row[:4] for row in base_tall], 8, 5)
    p, q = basis([reduce_mod_tall(row, base_tall) for row in perp], 5)
    assert (p[0], p[4], q[0], q[4]) == (1, 0, 0, 1)
    for a, b in [(1, slope) for slope in range(5)] + [(0, 1)]:
        line = tuple((a*x+b*y) % 5 for x, y in zip(p, q))
        completion = basis(base_tall + (line,), 5)
        tall = engine.merge(s+1, (completion, inner_tall))
        parent = engine.merge(2*s+1, (tall, wide))
        axis = project_solutions([[row[j] for row in parent] for j in (0, 1, 3)],
                                 [(row[2], *row[4:]) for row in parent])
        incidence = project_solutions([[a*row[9]-b*row[5] for row in graph]],
                                      [row[:5] for row in graph])
        assert axis == incidence


def check_separator(s, tall, wide):
    """Read back the normalized rejection row on S using the two actual children."""
    A, B = (0,1,1,2), (1,2,3,3)
    C, D = (0,4,1,4), (1,4,1,4)
    L = (1,4,0,0)
    assert all(dot(A+B, row) == 0 for row in tall)
    assert all(dot(C+D, row) == 0 for row in wide)
    assert (A[3]+3*C[3]) % 5 == 4
    for i, t in enumerate(ROOTS):
        feedback = 3*pow(t, s, 5) if t in (2, 3) else 0
        fibre_indices = [j for j, z in enumerate(ROOTS) if z*z % 5 == t]
        assert (D[i]-A[i]*feedback) % 5 == sum(L[j] for j in fibre_indices) % 5
        assert (B[i]-C[i]*t*feedback) % 5 == sum(ROOTS[j]*L[j] for j in fibre_indices) % 5
    assert (4*3+dot(L, (3,4,0,0))) % 5 == 1
    assert (4*4+dot(L, (3,4,4,0))) % 5 == 0


def run():
    engine = BoundaryRelations(5)
    assert engine.roots == ROOTS
    repeat = (1, 1)
    turn = (0, 1)
    for name, initial, depth, prefix in (
        ("P", 126, 50, (repeat,)), ("S", 62, 68, ((0, 0), turn))
    ):
        s, k = endpoint(initial, depth, prefix + (turn, repeat, repeat, turn))
        assert s % 2 == k % 2 == 1
        b, h = (s+1)//2, k//2
        base_tall = engine.recursive(b, h+1, h)
        square = engine.recursive(b, h+1, h+1)
        inner_tall = engine.recursive(b+1, h+1, h)
        wide = engine.recursive(s+1, k, k+1)
        parent = engine.recursive(2*s+1, 2*k+1, 2*k+1)
        # Independent exterior recurrence uses periodic forcing/residue coordinates.
        q = initial
        state = seed(4, q, 8, formal_series(4, q+18))
        for u, digit in (repeat,)*depth + prefix + (turn, repeat, repeat):
            state = exterior_digit(state, q, u, digit)
            q = 2*q+u
        assert q+1 == b
        for component, plane in (((0,1,0), base_tall), ((0,1,1), square), ((1,1,0), inner_tall)):
            check_boundary_plane(state[COMPONENTS.index(component)], plane, ROOTS, 5)
        state = exterior_digit(state, q, *turn)
        check_boundary_plane(state[COMPONENTS.index((1,0,1))], wide, ROOTS, 5)
        assert len(base_tall) == 3 and basis(base_tall+square, 5) == square
        (line,) = basis([reduce_mod_tall(row, base_tall) for row in square], 5)
        actual = {tuple(a*w % 5 for a in line) for w in range(5)}
        free_graph = class_relation(s, base_tall, inner_tall)
        graph = class_relation(s, base_tall, inner_tall, wide)
        # Query first, then (square input at 1, moment at 1) modulo base_tall.
        chart = tuple((*row[:5], row[5], row[9]) for row in graph)
        if name == 'S':
            assert chart == ((1,0,0,4,0,1,1), (0,1,0,2,2,0,4), (0,0,1,3,1,0,1))
            assert (line[0], line[4]) == (1,0)
            tall = engine.recursive(s+1, k+1, k)
            check_boundary_plane(state[COMPONENTS.index((1,1,0))], tall, ROOTS, 5)
            check_separator(s, tall, wide)
        else:
            assert chart == ((1,0,1,0,1,1,2), (0,1,2,3,4,0,1))
            assert (line[0], line[4]) == (1,3)
        check_completions(engine, s, base_tall, inner_tall, wide, graph)
        print(name, 'wide-restricted relation', chart, 'square line', (line[0], line[4]))
        for c, v in ((3, (3,4,0,0)), (4, (3,4,4,0))):
            free = fibre(free_graph, (c,)+v)
            restricted = fibre(graph, (c,)+v)
            assert restricted <= free
            assert bool(actual & restricted) == (basis(parent + ((0,0,c,0)+v,), 5) == parent)
            before = {(r[0], r[4]) for r in free}
            after = {(r[0], r[4]) for r in restricted}
            if name == 'S':
                assert before == {(c, y) for y in range(5)}
                assert after == {(c, (c + 4*v[0] + v[1]) % 5)}
            else:
                assert not before
            print(name, c, 'before wide', sorted(before), 'after', sorted(after))


if __name__ == '__main__':
    run()
