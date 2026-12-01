"""Exact normalized child queries at the two repeat digits over F_5."""
from itertools import product

from search.separating_suffix import endpoint
from search.terminal_boundary_relation import BoundaryRelations, basis


def run():
    engine = BoundaryRelations(5)
    repeat = (1, 1)
    suffix = ((0, 1), repeat, repeat)
    paths = ((126, 50, (repeat,) + suffix),
             (62, 68, ((0, 0), (0, 1)) + suffix),
             (126, 50, ((1, 0),)))
    moments = [(3, a, b, 0) for a, b in product(range(5), repeat=2)]
    for initial, count, prefix in paths:
        for depth in (1, 2):
            t, k = endpoint(initial, count, prefix + suffix[:depth+1])
            assert t % 2 == 0
            s = t // 2
            first, second = [engine.recursive(s+i, (k+1-i)//2, (k+1-i)//2)
                             for i in range(2)]

            def force(moment):
                return tuple(-3 * pow(z, s, 5) * x % 5 if z in (2, 3) else 0
                             for z, x in zip(engine.roots, moment))

            [(v, wanted)] = [(v, y) for v in moments for y in moments
                             if basis(first + (force(y) + v,), 5) == first]
            u = force(v)
            # Reduce the desired input against the input pivots. Keep the
            # corresponding output and every vertical row for the quotient.
            row = [0]*8
            for b in second:
                if any(b[:4]):
                    pivot = next(j for j, x in enumerate(b) if x)
                    row = [(a + u[pivot]*x) % 5 for a, x in zip(row, b)]
            assert tuple(row[:4]) == u
            vertical = tuple(b[4:] for b in second if not any(b[:4]))
            delta = tuple((a-b) % 5 for a, b in zip(wanted, row[4:]))
            accepts = basis(vertical + (delta,), 5) == vertical
            assert accepts == engine.terminal(engine.recursive(t, k, k))
            print(initial, prefix[0], depth, sum(not any(b[:4]) for b in first),
                  u, wanted, tuple(row[4:]), vertical, accepts)


if __name__ == '__main__':
    run()
