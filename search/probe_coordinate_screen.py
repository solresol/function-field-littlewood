"""Which shared coordinates decide the normalized F5 probe on the repeat cycle?"""
from itertools import combinations, product

from search.probe_split import BoundaryRelations, basis, endpoint, pair, split
from search.terminal_boundary_relation import null


def fibres(engine, length, digit):
    t, n = endpoint(126, length, (digit, (0, 1), (1, 1), (1, 1)))
    shape = ((t // 2 + 1) // 2 + 1, n // 4, n // 4 + 1)
    zero = (0,) * 4
    for parity in (1, 0, 1):
        shape, _, _ = split(*shape, parity, zero, zero, zero)
    assert shape[0] % 8 == 1
    start, size = 127 << (length-2), 9 << (length-2)
    sides = []
    for parity in (0, 1):
        child, _, _ = split(*shape, parity, zero, zero, zero)
        assert child == (start+1, size-int(parity == 1 and digit == (1, 0)), size)
        relation = engine.recursive(*child)
        rows = null(relation, 8, 5)
        side = set()
        for w in product(range(5), repeat=4):
            _, u, v = split(*shape, parity, (1, 1, 0, 0), (0, 0, 4, 0), w)
            point = (*u, *v)
            accepted = all(pair(row, point) == 0 for row in rows)
            if length == 52:
                assert accepted == (basis((*relation, point), 5) == relation)
            if accepted:
                side.add(w)
        sides.append(side)
    return sides


def project(side, indices):
    return {tuple(w[i] for i in indices) for w in side}


def run():
    engine = BoundaryRelations(5)
    screens = [s for k in range(1, 5) for s in combinations(range(4), k)]
    for length in range(50, 65):
        for digit in ((1, 0), (1, 1)):
            even, odd = fibres(engine, length, digit)
            if length == 52 and digit == (1, 0):
                assert even == {(3, 4, 4, 4)}
                assert odd == {(a, (a-1) % 5, 1, (2*a+2) % 5) for a in range(5)}
            screens = [s for s in screens if bool(project(even, s) & project(odd, s))
                       == bool(even & odd)]
    minimal = [tuple(i+1 for i in s) for s in screens
               if not any(set(r) < set(s) for r in screens)]
    assert minimal == [(1, 3), (1, 4), (2, 3, 4)]
    print("Inclusion-minimal deciding coordinate sets (one-based):", minimal)


if __name__ == '__main__':
    run()
