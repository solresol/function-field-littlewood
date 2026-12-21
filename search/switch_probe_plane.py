"""Check reduced fibre formulas on the F5 input plane at the 50-repeat switch."""
from itertools import product

from search.probe_split import BoundaryRelations, basis, endpoint, split


def run():
    engine = BoundaryRelations(5)
    t, n = endpoint(126, 50, ((1, 0), (0, 1), (1, 1), (1, 1)))
    shape = ((t // 2 + 1) // 2 + 1, n // 4, n // 4 + 1)
    zero = (0,) * 4
    for parity in (1, 0, 1):
        shape, _, _ = split(*shape, parity, zero, zero, zero)

    for parity in (0, 1):
        child, _, _ = split(*shape, parity, zero, zero, zero)
        relation = engine.recursive(*child)
        for h, s in product(range(5), repeat=2):
            if parity == 0:
                candidates = [(-h + 2*s, 4*s, h + 4*s, h + 2*s)]
            else:
                candidates = [(-2*h + a, -h + 3*s + a, 2*s + a, 4*s + a)
                              for a in range(5)]
            expected = {tuple(x % 5 for x in row) for row in candidates}
            for w in product(range(5), repeat=4):
                _, u, v = split(*shape, parity, (h+s, h, 0, 0), (0, 0, -h, 0), w)
                member = basis((*relation, (*u, *v)), 5) == relation
                assert member == (w in expected), (parity, h, s, w)
    print("Both fibre formulas agree with primal membership throughout the plane.")


if __name__ == '__main__':
    run()
