"""Full reachable boundary of the normalized F5 50-repeat switch."""
from itertools import product

from search.odd_switch_detection import BoundaryRelations, endpoint, null, pair, split, units
from search.terminal_boundary_relation import basis


def run():
    engine = BoundaryRelations(5)
    parent, size = endpoint(126, 50, ((1, 0), (0, 1), (1, 1), (1, 1)))
    start, k = (parent // 2 + 1) // 2 + 1, size // 4
    # The square has the unique normalized split (3,1,0,4),
    # independently enumerated by search.forced_grandchildren.
    def trace(vector):
        x = vector[0]
        u = (0, 0, -12 * pow(3, start, 5) * x, -2*x)
        v = (9*x, 3*x, x, 18*x)
        shape = start, k, k+1
        equations = []
        for j, parity in enumerate((1, 0, 1)):
            free = vector[1+4*j:5+4*j]
            child, a, b = split(*shape, 1-parity, u, v, free)
            rows = engine.recursive(*child)
            equations.extend(pair(row, (*a, *b)) for row in null(rows, 8, 5))
            shape, u, v = split(*shape, parity, u, v, free)
        return equations, (x, *u, *v), shape

    columns = [trace(w)[0] for w in units(13)]
    lifts = null(list(zip(*columns)), 13, 5)
    image = basis([trace(w)[1] for w in lifts], 5)
    assert image == ((1, 2, 2, 3, 2, 2, 0, 2, 4),)
    point = image[0][1:]
    shape = trace(units(13)[0])[2]
    fibres = []
    for parity in (0, 1):
        fibre = set()
        for w in product(range(5), repeat=4):
            child, u, v = split(*shape, parity, point[:4], point[4:], w)
            space = engine.recursive(*child)
            if basis((*space, (*u, *v)), 5) == space:
                fibre.add(w)
        fibres.append(fibre)
    assert fibres[0] == {(2, 0, 1, 1)}
    assert fibres[1] == {(t, (2+t)%5, (1+t)%5, (1+t)%5) for t in range(5)}
    print("Reachable boundary:", point, "even and odd moments:", *map(sorted, fibres))


if __name__ == '__main__':
    run()
