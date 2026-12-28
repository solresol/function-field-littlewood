"""Eliminate the last off-path split on both intact repeat-51 exits over F5."""
from itertools import product

from search.common_exit_rectangle import reached
from search.odd_switch_detection import BoundaryRelations, endpoint, null, pair, split, units
from search.repeat_compatibility import SUFFIX
from search.terminal_boundary_relation import basis


def run():
    engine = BoundaryRelations(5)
    common = (3, 0, 0, 2, 4, 1, 4, 1)
    repeat_constant = (3, 0, 0, 2, 4, 0, 0, 1)
    domains = []
    for exit_bit in (0, 1):
        t, n = endpoint(126, 51, ((1, exit_bit), *SUFFIX[1:]))
        node, points = reached(engine, (t, n, n), (1, 0))
        sibling, _, _ = split(*node, 1, (0,)*4, (0,)*4, (0,)*4)
        relation = engine.recursive(*sibling)
        annihilator = null(relation, 8, 5)

        def child(point, free):
            _, u, v = split(*node, 1, point[:4], point[4:], free)
            return (*u, *v)

        columns = [[pair(row, child(w[:8], w[8:])) for row in annihilator]
                   for w in units(12)]
        domain = basis([w[:8] for w in null(list(zip(*columns)), 12, 5)], 5)
        domains.extend(domain)
        assert len(domain) == 7 - exit_bit
        assert all(pair(common, w) == 0 for w in domain)
        assert len(points) == 5
        values = sorted(pair(common, point) for point in points)
        assert values == (list(range(5)) if exit_bit else [3]*5)
        if exit_bit:
            assert all(pair(repeat_constant, w) == 0 for w in domain)
            assert {pair(repeat_constant, w) for w in points} == {2}

        # Independent primal membership test on actual child coordinates:
        # enumerate the sibling relation and every possible normalized split.
        members = {tuple(sum(a*b for a, b in zip(weights, col)) % 5
                         for col in zip(*relation))
                   for weights in product(range(5), repeat=len(relation))}
        assert all(tuple(c % 5 for c in child(point, free)) not in members
                   for point in points for free in product(range(5), repeat=4))
    assert null(domains, 8, 5) == [list(common)]


if __name__ == '__main__':
    run()
