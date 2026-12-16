"""Locate the first root-one coefficient in the fixed switch's odd row tree."""
from itertools import product

from search.switch_parameter_transport import BoundaryRelations, endpoint, null, split


def units(n):
    return [tuple(int(i == j) for i in range(n)) for j in range(n)]


def pair(row, column):
    return sum(a*b for a, b in zip(row, column, strict=True)) % 5


def row_map(engine, shape, columns):
    """Index every raw annihilator row by its pullback; require injectivity."""
    basis = null(engine.recursive(*shape), 8, 5)
    result = {}
    for weights in product(range(5), repeat=len(basis)):
        row = tuple(sum(a*r[i] for a, r in zip(weights, basis)) % 5 for i in range(8))
        key = tuple(pair(row, column) for column in columns)
        assert key not in result
        result[key] = row
    return result


def decompose(engine, shape, row):
    maps, shapes = [], []
    for parity in (0, 1):
        cols = []
        for w in units(12):
            child, u, v = split(*shape, parity, w[:4], w[4:8], w[8:])
            cols.append((*u, *v))
        shapes.append(child)
        maps.append(row_map(engine, child, cols))
    target = (*row, 0, 0, 0, 0)
    pairs = [(l, maps[1][r]) for key, l in maps[0].items()
             if (r := tuple((a-b) % 5 for a, b in zip(target, key))) in maps[1]]
    assert len(pairs) == 1
    return list(zip(shapes, pairs[0]))


def run():
    engine = BoundaryRelations(5)
    t, n = endpoint(126, 50, ((1, 0), (0, 1), (1, 1), (1, 1)))
    s, k = (t//2+1)//2, n//4
    cols = []
    for w in units(14):
        a, b, c, d, *rest = w
        x, y, v1, v2, v3, v4 = rest[4:]
        u = (0, -3*pow(2,s+1,5)*c, -3*pow(3,s+1,5)*d, 2*(x-y))
        v = (3*(v1+v4), a, b, 3*(v2+v3))
        child, u, v = split(s+1, k, k+1, 1, u, v, rest[:4])
        cols.append((*u, *v))
    target = (2,3,0,0,1,1,1,3,0,0,0,0,0,0)
    layer = [(child, row_map(engine, child, cols)[target])]
    # Also propagate the actual X column, independent of the row pairing lemma.
    signal = [cols[8]]
    for depth, expected in enumerate(([0], [0, 0], [4, 1, 0, 0])):
        coeffs = [row[0] for _, row in layer]
        values = [pair(row, col) for (_, row), col in zip(layer, signal, strict=True)]
        assert coeffs == expected
        assert values == [(-2*c) % 5 for c in expected]
        print(depth, coeffs, values)
        if depth < 2:
            next_signal = []
            for (shape, _), col in zip(layer, signal, strict=True):
                for parity in (0, 1):
                    _, u, v = split(*shape, parity, col[:4], col[4:], (0,)*4)
                    next_signal.append((*u, *v))
            signal = next_signal
            layer = [item for shape, row in layer for item in decompose(engine, shape, row)]


if __name__ == '__main__':
    run()
