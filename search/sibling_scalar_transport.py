"""Recover boundary laws and obstruct a phase-independent F5 moment scalar."""
from itertools import product

from search.odd_switch_detection import BoundaryRelations, endpoint, null, pair, split, units
from search.terminal_boundary_relation import basis


def geometry(length, digit):
    t, n = endpoint(126, length, (digit, (0, 1), (1, 1), (1, 1)))
    return (t // 2 + 1) // 2 + 1, n // 4, n // 4 + 1


def pullback(engine, shape, parity):
    columns = []
    for w in units(12):
        child, u, v = split(*shape, parity, w[:4], w[4:8], w[8:])
        columns.append((*u, *v))
    relation = engine.recursive(*child)
    return [tuple(pair(r, c) for c in columns) for r in null(relation, 8, 5)]


def run():
    engine = BoundaryRelations(5)
    zero = (0,) * 4
    independent = []
    laws = ((2, 3, 3, 2, 0, 2, 3, 0), (2, 4, 1, 3, 2, 4, 4, 2))
    scalar = (1, 0, 4, 0)
    for length, digit in ((50, (1, 0)), (50, (1, 1)), (51, (1, 0)), (52, (1, 0))):
        shape = geometry(length, digit)
        for parity in (1, 0, 1):
            shape, _, _ = split(*shape, parity, zero, zero, zero)
        for parity in (0, 1):
            rows = pullback(engine, shape, parity)
            if length == 50:
                law = laws[parity] + scalar
                assert basis(rows + [law], 5) == basis(rows, 5)
            for direction in null([r[8:] for r in rows], 4, 5):
                # Check the primal image independently of row elimination.
                child, u, v = split(*shape, parity, zero, zero, direction)
                space = engine.recursive(*child)
                assert basis((*space, (*u, *v)), 5) == space
                if len(basis(independent + [direction], 5)) > len(independent):
                    print(length, digit, parity, direction)
                    independent.append(direction)
    assert len(independent) == 4
    point = (2, 2, 3, 2, 2, 0, 2, 4)
    assert [(-pair(law, point)) % 5 for law in laws] == [1, 4]

    # Other exit's wide input from the unique outer square split (4,1,1,4).
    shape = geometry(50, (1, 1))
    s = shape[0]
    boundaries = {((0, -3*pow(2,s,5), -12*pow(3,s,5), -2), (9,4,1,9))}
    for parity in (1, 0, 1):
        following = set()
        for u, v in boundaries:
            for w in product(range(5), repeat=4):
                sib, a, b = split(*shape, 1-parity, u, v, w)
                space = engine.recursive(*sib)
                if basis((*space, (*a, *b)), 5) == space:
                    child, a, b = split(*shape, parity, u, v, w)
                    following.add(tuple(x % 5 for x in (*a, *b)))
        shape, _, _ = split(*shape, parity, zero, zero, zero)
        boundaries = {(p[:4], p[4:]) for p in following}
    rows = [pullback(engine, shape, parity) for parity in (0, 1)]
    assert all(len(basis([r[8:] for r in side], 5)) == len(side) == 4 for side in rows)
    equal = set()
    matched = set()
    for u, v in boundaries:
        point = u + v
        if pair(laws[0], point) == pair(laws[1], point):
            equal.add(point)
        if any(all(pair(r, point + w) == 0 for side in rows for r in side)
               for w in product(range(5), repeat=4)):
            matched.add(point)
    assert len(boundaries) == 25 and len(equal) == 5
    assert matched == {(1, 1, 1, 3, 2, 4, 4, 1)} and matched <= equal
    print('Other exit boundary, equal and matched counts:', len(boundaries), len(equal), len(matched))
    print('Matched:', sorted(matched))


if __name__ == '__main__':
    run()
