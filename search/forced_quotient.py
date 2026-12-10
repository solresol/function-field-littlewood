"""Compare the forced wide relation and its sibling on the fixed separator."""
from itertools import combinations, product

from search.separating_suffix import endpoint
from search.terminal_boundary_relation import BoundaryRelations, basis


def contains(space, point):
    return basis(space + (point,), 5) == space


def run():
    engine = BoundaryRelations(5)
    for digit, accepts in (((1, 0), False), ((1, 1), True)):
        t, n = endpoint(126, 50, (digit, (0, 1), (1, 1), (1, 1)))
        s, k = t // 2 + 1, n // 2
        assert t % 8 == 4 and n % 4 == 3
        sibling = engine.recursive(s - 1, k + 1, k + 1)
        wide = engine.recursive(s, k - 1, k)
        square = engine.recursive(s, k, k)
        assert len(wide) == 5
        for a, b in combinations(range(4), 2):
            columns = (a, b, a + 4, b + 4)
            assert len(basis([tuple(row[i] for i in columns) for row in wide], 5)) == 4
        hits = [set(), set(), set()]
        for split in product(range(5), repeat=4):
            a, b, c, d = split
            even, odd = (3, a, b, 0), (3, c, d, 0)
            for i, (other, own, space) in enumerate(((odd, even, sibling),
                                                    (even, odd, wide),
                                                    (even, odd, square))):
                forcing = tuple((-3 * pow(z, t // 2, 5) * x) % 5 if z in (2, 3) else 0
                                for z, x in zip(engine.roots, other, strict=True))
                if contains(space, forcing + own):
                    hits[i].add(split)
        common = {(4, 1, 3, 0)} if accepts else set()
        assert hits[0] & hits[1] == hits[0] & hits[2] == common
        assert [len(h) for h in hits] == [1, 5, int(accepts)]
        assert engine.terminal(engine.recursive(t, n, n)) == accepts
        print(digit, s, k, sorted(hits[0]), sorted(common))


if __name__ == '__main__':
    run()
