"""Replay the nonprojective accepting primitive return over F_5."""
from search.separating_suffix import endpoint, exterior_digit
from search.fraction_free_block import residual, seed
from search.terminal_boundary_relation import BoundaryRelations
from search.terminal_prime_obstruction import formal_series


def run():
    suffix = ((0, 0), (0, 1), (0, 1), (1, 1), (1, 1))
    t, k = endpoint(62, 68, suffix)
    engine = BoundaryRelations(5)
    identity = tuple(tuple(int(i == j) for j in range(4)) for i in range(4))
    for a, primitive_rows in enumerate((((4, 2, 0, 3), (4, 0, 2, 2)),
                                        ((4, 0, 2, 2), (4, 2, 0, 3)))):
        size = (k + 1 - a) // 2
        plane = engine.recursive(t // 2 + a, size, size)
        assert tuple(row[:4] for row in plane) == identity
        assert tuple(row[4:] for row in plane[1:3]) == primitive_rows
    assert t % 8 == 4 and engine.terminal(engine.recursive(t, k, k))

    q = 62
    state = seed(4, q, 8, formal_series(4, 80))
    for u, v in ((1, 1),) * 68 + suffix:
        state = exterior_digit(state, q, u, v)
        q = 2*q + u
    assert q + 1 == t and state[0]
    assert not any(x % 5 for x in residual(state[0], 4).values())
    print(t, k)


if __name__ == '__main__':
    run()
