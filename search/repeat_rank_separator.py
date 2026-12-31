"""Separate constant third-sibling residuals with the same rank data over F5."""
from search.common_exit_rectangle import (
    COMPONENTS, check_boundary_plane, exterior_digit, formal_series, seed,
)
from search.repeat_compatibility import REPEAT, SPLITS, TARGET
from search.sibling_border import equations, primitive_rank
from search.third_sibling_covector import (
    BoundaryRelations, SUFFIX, basis, endpoint, null, pair, reached, split, units,
)


def ranks(engine, shape):
    # Parameter order: parent forcing, parent moments, four private values.
    matching = []
    for side in (0, 1):
        columns = []
        for w in units(12):
            child, u, v = split(*shape, side, w[:4], w[4:8], w[8:])
            columns.append((*u, *v))
        for row in null(engine.recursive(*child), 8, 5):
            matching.append([pair(row, c) for c in columns])
    primitive = [units(12)[i] for i in (1, 2, 5, 6)]
    ranks = len(basis(matching, 5)), len(basis(matching + primitive, 5))
    assert ranks[1] - ranks[0] == primitive_rank(engine.recursive(*shape))
    return ranks


def replay(engine, shape, line):
    points = {TARGET}
    for depth, side in enumerate((1, 0, 0)):
        if depth == 2:
            assert points == line
        sibling = split(*shape, 1-side, TARGET[:4], TARGET[4:], SPLITS[0])[0]
        rows = null(engine.recursive(*sibling), 8, 5)
        accepted = set()
        outputs = set()
        for point in points:
            for free in SPLITS:
                _, u, v = split(*shape, 1-side, point[:4], point[4:], free)
                if all(pair(row, (*u, *v)) == 0 for row in rows):
                    accepted.add(point)
                    child, u, v = split(*shape, side, point[:4], point[4:], free)
                    outputs.add(tuple(x % 5 for x in (*u, *v)))
        if depth == 2:
            return accepted
        assert outputs
        shape, points = child, outputs


def run():
    engine = BoundaryRelations(5)
    q = 126
    state = seed(4, q, 8, formal_series(4, 144))
    for length in range(33):
        state = exterior_digit(state, q, *REPEAT)
        q = 2*q + 1
        if length not in (14, 32):
            continue
        t, n = endpoint(126, length, SUFFIX)
        node, line = reached(engine, (t, n, n), (1, 0))
        a, m, k = split(*node, 1, TARGET[:4], TARGET[4:], SPLITS[0])[0]
        assert (a, m) == (q+2, k+1) and len(line) == 5
        shapes = ((a, k, k), (a, k-1, k), (a, k, m))
        assert [ranks(engine, s) for s in shapes] == [(8, 12), (7, 11), (7, 11)]
        for i, j in ((0, 0), (0, 1), (1, 0)):
            form = state[COMPONENTS.index((1, i, j))]
            check_boundary_plane(form, engine.recursive(a, k+i, k+j), engine.roots, 5)
        row, = equations(engine.recursive(a, k, m), node)
        origin = min(line)
        direction, = basis([[x-y for x, y in zip(p, origin)] for p in line], 5)
        assert pair(row, direction) == 0
        value = pair(row, origin)
        assert value == (3 if length == 14 else 0)
        assert replay(engine, (t, n, n), line) == (set() if value else line)
        print(length, row, origin, direction, value)


if __name__ == '__main__':
    run()
