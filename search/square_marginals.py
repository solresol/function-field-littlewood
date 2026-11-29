"""Separate square-domain and zero-input moment data on the two F_5 rays."""
from itertools import product

from search.fraction_free_block import residual, seed
from search.separating_suffix import endpoint, exterior_digit
from search.terminal_boundary_relation import BoundaryRelations, basis
from search.terminal_prime_obstruction import formal_series


def marginals(relation):
    domain = basis([row[:4] for row in relation], 5)
    vertical = tuple(row[4:] for row in relation if not any(row[:4]))
    return domain, vertical


def run():
    engine = BoundaryRelations(5)
    repeat = (1, 1)
    separator = ((0, 1), repeat, repeat)
    controls = ((126, 50, (repeat,) + separator, False),
                (62, 68, ((0, 0), (0, 1)) + separator, True))
    snapshots = []
    for initial, count, prefix, accepted in controls:
        t, k = endpoint(initial, count, prefix + separator[:1])
        assert (t % 8, k % 8) == (7, 7)
        snapshots.append(tuple(marginals(engine.recursive(t+d, k+i, k+i))
                               for d, i in product(range(2), repeat=2)))
        q = initial
        state = seed(4, q, 8, formal_series(4, q+18))
        for u, v in (repeat,) * count + prefix + separator:
            state = exterior_digit(state, q, u, v)
            q = 2*q + u
        t, k = endpoint(initial, count, prefix + separator)
        assert q+1 == t and state[0]
        assert (not any(x % 5 for x in residual(state[0], 4).values())) == accepted
        assert engine.terminal(engine.recursive(t, k, k)) == accepted
    assert snapshots[0] == snapshots[1]
    print(snapshots[0])


if __name__ == '__main__':
    run()
