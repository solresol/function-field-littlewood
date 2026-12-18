"""Resolve the preceding split of the 18 December odd-sibling probe in F_5."""
from itertools import product

from search.odd_switch_detection import BoundaryRelations, endpoint, null, pair, split, units
from search.terminal_boundary_relation import basis


def run():
    engine = BoundaryRelations(5)
    zero = (0,) * 4
    for digit in ((1, 0), (1, 1)):
        t, n = endpoint(126, 50, (digit, (0, 1), (1, 1), (1, 1)))
        shape = ((t // 2 + 1) // 2 + 1, n // 4, n // 4 + 1)
        for parity in (1, 0):
            shape, _, _ = split(*shape, parity, zero, zero, zero)
        child, u2, v2 = split(*shape, 1, zero, zero, units(4)[1])
        _, u3, v3 = split(*shape, 1, zero, zero, units(4)[2])
        probe = tuple((int(i == 0) - a - b) % 5 for i, (a, b) in
                      enumerate(zip((*u2, *v2), (*u3, *v3), strict=True)))
        assert probe == (1, 1, 0, 0, 0, 0, 4, 0)
        for parity in (0, 1):
            grandchild, _, _ = split(*child, parity, zero, zero, zero)
            relation = engine.recursive(*grandchild)
            rows = null(relation, 8, 5)

            def response(w, h):
                _, u, v = split(*child, parity, [h*x for x in probe[:4]],
                                [h*x for x in probe[4:]], w)
                return (*u, *v)

            columns = [response(w, 0) for w in units(4)] + [response(zero, 1)]
            equations = basis([tuple(pair(r, col) for col in columns) for r in rows], 5)
            print(digit, parity, equations)
            # Independent of the dual projection, insert the actual split into
            # the primal row span for every normalized free tuple.
            for w in product(range(5), repeat=4):
                belongs = basis((*relation, response(w, 1)), 5) == relation
                if parity == 0:
                    expected = w == (4, 0, 1, 1)
                elif digit == (1, 0):
                    t0 = w[3]
                    expected = w == ((t0-2) % 5, (t0-1) % 5, t0, t0)
                else:
                    expected = w == (2, 3, 4, 4)
                assert belongs == expected == all(pair(row, (*w, 1)) == 0 for row in equations)


if __name__ == '__main__':
    run()
