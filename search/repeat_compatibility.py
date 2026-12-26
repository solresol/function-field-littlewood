"""Recover the two F5 charts and square spaces used in RepeatCompatibility.lean."""

from itertools import product

from search.fraction_free_block import residual, seed
from search.odd_switch_detection import BoundaryRelations, endpoint, pair, split
from search.separating_suffix import exterior_digit
from search.sibling_scalar_transport import pullback
from search.terminal_boundary_relation import basis
from search.terminal_prime_obstruction import formal_series

SPLITS = tuple(product(range(5), repeat=4))
ZERO = (0,) * 4
TARGET = ZERO + (1, 0, 0, 0)
REPEAT = (1, 1)
SUFFIX = (REPEAT, (0, 1), REPEAT, REPEAT)

# Scale, first forcing coordinate, second forcing coordinate, respectively.
CHARTS = {
    50: ((0, 0, 1, 0, 1, 1, 0, 1), (1, 0, 1, 3, 1, 1, 0, 0), (0, 1, 4, 0, 0, 2, 4, 0)),
    51: ((0, 0, 0, 4, 2, 2, 2, 2), (1, 0, 0, 3, 3, 0, 2, 4), (0, 1, 3, 4, 0, 4, 0, 1)),
}
SQUARES = {
    50: ((1, 0, 0, 0, 4, 2, 1, 0), (0, 1, 0, 0, 2, 2, 3, 3),
         (0, 0, 1, 0, 1, 3, 3, 1), (0, 0, 0, 1, 0, 3, 1, 0)),
    51: ((1, 0, 0, 2, 0, 1, 2, 2), (0, 1, 0, 2, 0, 1, 0, 0),
         (0, 0, 1, 4, 0, 0, 3, 0), (0, 0, 0, 0, 1, 1, 2, 2)),
}


def reachable_plane(engine, length):
    """Exhaust the omitted siblings in the relaxed query, before the final merge."""
    t, n = endpoint(126, length, SUFFIX)
    shape = (t, n, n)
    points = {TARGET}
    sizes = []
    last_fibres = {}
    for depth, parity in enumerate((1, 1, 1, 0, 1)):
        if depth == 1:
            # The prior wide test deletes exactly the last row of the odd square.
            t, m, n = shape
            assert m == n and n % 2 == 1
            shape = (t, m - 1, n)
        sibling = split(*shape, 1 - parity, ZERO, ZERO, ZERO)[0]
        space = engine.recursive(*sibling)
        following = set()
        for point in points:
            if depth == 4:
                last_fibres[point] = set()
            for w in SPLITS:
                _, a, b = split(*shape, 1 - parity, point[:4], point[4:], w)
                if basis((*space, (*a, *b)), 5) == space:
                    _, u, v = split(*shape, parity, point[:4], point[4:], w)
                    target = tuple(i % 5 for i in (*u, *v))
                    following.add(target)
                    if depth == 4:
                        last_fibres[point].add(target[:2])
        shape = split(*shape, parity, ZERO, ZERO, ZERO)[0]
        points = following
        sizes.append(len(points))
    assert sizes == [1, 1, 5, 25, 25]
    offset, dx, dy = CHARTS[length]
    plane = {tuple((c + x*a + y*b) % 5 for c, a, b in zip(offset, dx, dy, strict=True))
             for x, y in product(range(5), repeat=2)}
    assert points == plane and shape[0] % 8 == 1
    # The second and third incoming forcing entries parametrize the entire
    # preceding plane. Check the outgoing chart fibre for each incoming point.
    assert {point[1:3] for point in last_fibres} == set(product(range(5), repeat=2))
    for point, fibre in last_fibres.items():
        a, b = point[1:3]
        if length == 50:
            expected = {((1 + 2*a) % 5, y) for y in range(5) if b == (1 + 3*a) % 5}
        else:
            expected = {((4 + 3*a + 4*b) % 5, (1 + 2*a + 4*b) % 5)}
        assert fibre == expected
    return shape


def chart_equations(engine, shape, chart):
    """Eliminate the four shared moments before reading rows on (x,y,h)."""
    offset, dx, dy = chart
    rows = []
    for parity in (0, 1):
        for r in pullback(engine, shape, parity):
            rows.append((*r[8:], *(pair(r[:8], col) for col in (dx, dy, offset))))
    return tuple(row[4:] for row in basis(rows, 5) if not any(row[:4]))


def run():
    engine = BoundaryRelations(5)
    for length in (50, 51):
        shape = reachable_plane(engine, length)
        children = [split(*shape, parity, ZERO, ZERO, ZERO)[0] for parity in (0, 1)]
        assert children[0] == children[1]
        assert engine.recursive(*children[0]) == SQUARES[length]
        rows = chart_equations(engine, shape, CHARTS[length])
        expected = ((1, 0, 4), (0, 1, 4)) if length == 50 else (
            (1, 0, 0), (0, 1, 0), (0, 0, 1))
        assert rows == expected
        if length == 51:
            # Control: change the square while holding yesterday's chart fixed.
            assert chart_equations(engine, shape, CHARTS[50]) == expected

        # Independent terminal decision on the intact square, using integer-seeded
        # exterior forms in residue coordinates rather than the root-moment solver.
        q = 126
        state = seed(4, q, 8, formal_series(4, q + 18))
        for u, v in (REPEAT,) * length + SUFFIX:
            state = exterior_digit(state, q, u, v)
            q = 2*q + u
        t, n = endpoint(126, length, SUFFIX)
        assert t == q + 1
        accepts = not any(v % 5 for v in residual(state[0], 4).values())
        assert accepts == engine.terminal(engine.recursive(t, n, n)) == (length == 50)
        print(length, 'square child', children[0], 'boundary rows (x,y,h)', rows,
              'intact square accepts', accepts)


if __name__ == '__main__':
    run()
