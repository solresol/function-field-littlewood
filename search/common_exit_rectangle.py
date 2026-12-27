"""Compare both intact exits on a common depth-three rectangle over F5."""
from itertools import product

from search.fraction_free_block import COMPONENTS, check_boundary_plane, seed
from search.separating_suffix import exterior_digit
from search.terminal_prime_obstruction import formal_series
from search.odd_switch_detection import BoundaryRelations, endpoint, null, pair, split, units
from search.repeat_compatibility import SUFFIX, TARGET
from search.terminal_boundary_relation import basis


def reached(engine, shape, path):
    """Project three off-path sibling constraints, retaining normalization scale."""
    def trace(vector):
        point = tuple(vector[0] * x for x in TARGET)
        node = shape
        equations = []
        for depth, side in enumerate(path):
            free = vector[1 + 4*depth:5 + 4*depth]
            sibling, u, v = split(*node, 1-side, point[:4], point[4:], free)
            equations.extend(pair(row, (*u, *v)) for row in null(engine.recursive(*sibling), 8, 5))
            node, u, v = split(*node, side, point[:4], point[4:], free)
            point = (*u, *v)
        return equations, (vector[0], *point), node

    columns = [trace(unit)[0] for unit in units(1 + 4*len(path))]
    lifts = null(list(zip(*columns)), 1 + 4*len(path), 5)
    image = basis([trace(vector)[1] for vector in lifts], 5)
    points = {tuple(sum(w*x for w, x in zip(weights, col)) % 5 for col in zip(*image))
              for weights in product(range(5), repeat=len(image))}
    return trace(units(1 + 4*len(path))[0])[2], {row[1:] for row in points if row and row[0] == 1}


def run():
    engine = BoundaryRelations(5)
    path = (1, 0, 0)
    for length in (50, 51):
        shapes, demands = [], []
        for digit in ((1, 0), (1, 1)):
            t, n = endpoint(126, length, (digit, *SUFFIX[1:]))
            shape, points = reached(engine, (t, n, n), path)
            shapes.append(shape)
            demands.append(points)
            print(length, digit, 'normalized off-path image sizes',
                  [len(reached(engine, (t, n, n), path[:j])[1]) for j in (1, 2, 3)])

        t, n, cols = shapes[0]
        assert n == cols and shapes[1] == (t, n+1, n+1)
        q = 126
        state = seed(4, q, 8, formal_series(4, q+18))
        for digit in ((1, 1),) * (length + 1):
            state = exterior_digit(state, q, *digit)
            q = 2*q+1
        assert (t, n) == endpoint(126, length, ((1, 1),))
        spaces = []
        for i, j in ((0, 1), (0, 0), (1, 1), (1, 0)):
            space = engine.recursive(t, n+i, n+j)
            check_boundary_plane(state[COMPONENTS.index((0, i, j))], space, engine.roots, 5)
            spaces.append(space)

        if length == 51:
            assert demands == [set(), set()]
            continue
        lower = (3, 3, 4, 3, 1, 1, 4, 0)
        upper = (0, 3, 2, 3, 3, 2, 2, 0)
        assert demands == [{lower}, {upper}]
        assert [len(s) for s in spaces] == [5, 4, 4, 3]
        for point, expected in ((lower, [False]*4), (upper, [True, False, True, False])):
            assert [basis((*s, point), 5) == s for s in spaces] == expected
        obstruction = (0, 1, 4, 2, 2, 0, 1, 0)
        assert all(pair(obstruction, row) == 0 for row in spaces[0])
        assert pair(obstruction, lower) == 1


if __name__ == '__main__':
    run()
