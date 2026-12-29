"""Predict the third sibling equations from the transposed borders over F5."""
from search.third_sibling_covector import (
    BoundaryRelations, SUFFIX, basis, endpoint, null, pair, reached, split, units,
)


def primitive_rank(space):
    return len(basis([[x[i] for i in (1, 2, 5, 6)] for x in space], 5))


def equations(space, node):
    constraints = [[x[i] for x in space] for i in (1, 2, 5, 6)]
    rows = []
    for weights in null(constraints, len(space), 5):
        y = tuple(pair(weights, col) for col in zip(*space))
        row = []
        for w in units(8):
            _, u, v = split(*node, 1, w[:4], w[4:], (0,)*4)
            row.append((pair(y[:4], v) - pair(y[4:], u)) % 5)
        rows.append(row)
    return basis(rows, 5)


def run():
    engine = BoundaryRelations(5)
    for length in (50, 51):
        borders, tests = [], []
        for bit in (0, 1):
            t, n = endpoint(126, length, ((1, bit), *SUFFIX[1:]))
            node, points = reached(engine, (t, n, n), (1, 0))
            a, m, k = split(*node, 1, *((0,)*4,)*3)[0]
            assert m == k+1 and len(points) == 5
            if not bit:
                anchor = a, m, node[0]
                square = engine.recursive(a, m, m)
                shared = equations(square, node)
            assert anchor == (a, m-bit, node[0])
            wide = engine.recursive(a, k, m)
            assert len(wide) == 5 and basis((*wide, *square), 5) == wide
            borders.append(wide)
            rows = equations(wide, node)
            tests.append(rows)
            # Cross-check against primal projection of the original tall sibling.
            tall = engine.recursive(a, m, k)
            direct = null([[x[i] for i in (0, 3, 4, 7)] for x in tall], 4, 5)
            columns = []
            for w in units(8):
                _, u, v = split(*node, 1, w[:4], w[4:], (0,)*4)
                columns.append((u[0], u[3], v[0], v[3]))
            assert rows == basis([[pair(r, c) for c in columns] for r in direct], 5)
            assert len(rows) - len(shared) == 1 + primitive_rank(square) - primitive_rank(wide)
            if length == 51 and bit:
                assert units(8)[3] in wide
                extra = (0, 0, 0, 0, 0, 4, 1, 0)
                assert basis((*shared, extra), 5) == rows
                assert {(pair(extra, p) - 2*pair(shared[0], p)) % 5 for p in points} == {2}
                assert {pair(shared[0], p) for p in points} == set(range(5))
        assert borders[0] != borders[1]
        assert len(square) == 4
        ranks = tuple(map(primitive_rank, (square, *borders)))
        assert ranks == ((4, 4, 4) if length == 50 else (3, 4, 3))
        assert len(basis(tests[0]+tests[1], 5)) == 2
        print(length, ranks, shared, tests)


if __name__ == '__main__':
    run()
