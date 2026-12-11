"""Pull the two fixed forced wide queries one odd-start digit further."""
from itertools import product

from search.forced_quotient import contains
from search.separating_suffix import endpoint
from search.terminal_boundary_relation import BoundaryRelations, null


def run():
    engine = BoundaryRelations(5)
    cases = (
        ((1, 0), (1, 2), (3, 4, 2, 0), (3, 1, 0, 4), False),
        ((1, 1), (2, 3), (3, 3, 0, 0), (4, 1, 1, 4), True),
    )
    for digit, (x, y), v, square_split, accepts in cases:
        parent, size = endpoint(126, 50, (digit, (0, 1), (1, 1), (1, 1)))
        t, n = parent // 2 + 1, size // 2
        s, k = t // 2, n // 2
        assert t == 2 * s + 1 and n == 2 * k + 1
        square = engine.recursive(s + 1, k, k)
        wide = engine.recursive(s + 1, k, k + 1)
        square_hits, wide_hits = set(), set()
        for split in product(range(5), repeat=4):
            a, b, c, d = split
            even = ((v[0] + v[3]) * 3 % 5, a, b, (v[1] + v[2]) * 3 % 5)
            odd = ((v[0] - v[3]) * 3 % 5, c, d, (v[1] - v[2]) * 4 % 5)
            for i, other, own, space, hits in (
                (0, even, odd, square, square_hits), (1, odd, even, wide, wide_hits)
            ):
                fibre = x + y if i == 0 else 2 * (x - y)
                forcing = (0, *(-3 * pow(z, s+i, 5) * other[z-1] % 5
                                for z in (2, 3)), fibre % 5)
                point = forcing + own
                if contains(space, point):
                    hits.add(split)
                if split == square_split and i == 1:
                    residues = [sum(a*b for a, b in zip(row, point, strict=True)) % 5
                                for row in null(space, 8, 5)]
                    print(digit, 'wide query at square split', point, 'residues', residues)
                    assert any(residues) == (not accepts)
        assert square_hits == {square_split} and len(wide_hits) == 5
        assert (square_split in wide_hits) == accepts
        if not accepts:
            assert {split[1] for split in wide_hits} == {4}
        print('square', square_split, 'wide', sorted(wide_hits))


if __name__ == '__main__':
    run()
