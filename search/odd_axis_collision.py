"""Pull back both final root-3 queries to the original F5 collision rectangles."""
from itertools import product

from search.separating_suffix import endpoint
from search.terminal_boundary_relation import BoundaryRelations, basis


def run():
    engine = BoundaryRelations(5)
    repeat = (1, 1)
    suffix = ((0, 1), repeat, repeat)
    paths = (
        ("P", 126, 50, (repeat,) + suffix),
        ("S", 62, 68, ((0, 0), (0, 1)) + suffix),
    )
    roots = engine.roots
    assert tuple(roots) == (1, 2, 3, 4)
    for label, initial, count, prefix in paths:
        s, k = endpoint(initial, count, prefix + suffix[:1])
        # After two repeats the final second square has shift 2s+1, size 2k+1.
        children = [engine.recursive(s+1, k+1, k), engine.recursive(s+1, k, k+1)]
        for c, wanted in ((3, (3, 4, 0, 0)), (4, (3, 4, 4, 0))):
            hits = [set(), set()]
            for free in product(range(5), repeat=4):
                even, odd = [list((0, *pair, 0)) for pair in (free[:2], free[2:])]
                for root in (1, 2):
                    i = roots.index(root**2 % 5)
                    v, opposite = wanted[root-1], wanted[roots.index((-root) % 5)]
                    even[i] = (v + opposite) * 3 % 5
                    odd[i] = (v - opposite) * pow(2*root, -1, 5) % 5
                for parity, (other, output) in enumerate(((even, odd), (odd, even))):
                    u = tuple(((c * 3**parity if z == 4 else 0) -
                               (3 * pow(z, s+parity, 5) * x if z in (2, 3) else 0)) % 5
                              for z, x in zip(roots, other))
                    child = children[parity]
                    if basis(child + (u + tuple(output),), 5) == child:
                        hits[parity].add(free)
            joint = hits[0] & hits[1]
            query = (0, 0, c, 0) + wanted
            square = engine.recursive(2*s+1, 2*k+1, 2*k+1)
            assert bool(joint) == (basis(square + (query,), 5) == square)
            print(label, c, len(hits[0]), len(hits[1]), sorted(joint))


if __name__ == "__main__":
    run()
