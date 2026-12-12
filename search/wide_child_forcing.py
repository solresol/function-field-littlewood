"""Which parity children force the root-3 moment on the December separator?"""
from itertools import product

from search.separating_suffix import endpoint
from search.terminal_boundary_relation import BoundaryRelations, basis, null


def constraints(engine, t, n, s, x, y, v, parity):
    """Affine annihilator rows, variables a,b,c,d then four inner moments."""
    col = (t + parity) % 2
    child = engine.recursive((t + parity + col) // 2, (n+1-parity)//2,
                             (n+2-col)//2)
    exponent = (t + parity - col) // 2

    def point(variables):
        a, b, c, d, e, f, g, h = variables
        u = (0, -3*pow(2, s+1, 5)*c, -3*pow(3, s+1, 5)*d, 2*(x-y))
        out = (3*(v[0]+v[3]), a, b, 3*(v[1]+v[2]))
        halves = ((3*(out[0]+out[3]), e, f, 3*(a+b)),
                  (3*(out[0]-out[3]), g, h, 4*(a-b)))
        other = halves[1-col]
        forcing = [0]*4
        for z, value in enumerate(u, 1):
            forcing[z*z % 5-1] += z**parity * value
        for z in (2, 3):
            forcing[z-1] -= 3*pow(z, exponent, 5)*other[z-1]
        return tuple(forcing) + halves[col]

    zero = point([0]*8)
    columns = [point([int(i == j) for i in range(8)]) for j in range(8)]
    return [[sum(h*(u-v) for h, u, v in zip(row, column, zero)) % 5
             for column in columns] + [sum(h*v for h, v in zip(row, zero)) % 5]
            for row in null(child, 8, 5)]


def run():
    engine = BoundaryRelations(5)
    for digit, x, y, v in (((1, 0), 1, 2, (3, 4, 2, 0)),
                           ((1, 1), 2, 3, (3, 3, 0, 0))):
        parent, size = endpoint(126, 50, (digit, (0, 1), (1, 1), (1, 1)))
        s, k = (parent//2+1)//2, (size//2)//2
        children = [constraints(engine, s+1, k, s, x, y, v, i) for i in (0, 1)]
        switch = digit == (1, 0)
        for label, rows in zip(('even', 'odd', 'both'), (*children, sum(children, []))):
            # Eliminate inner variables before reading constraints on the split.
            reduced = basis([r[4:8]+r[:4]+r[8:] for r in rows], 5)
            projected = [r[4:] for r in reduced if not any(r[:4])]
            splits = {z for z in product(range(5), repeat=4)
                      if all((sum(i*j for i, j in zip(z, r)) + r[-1]) % 5 == 0
                             for r in projected)}
            if label == 'both':
                expected = ({(a, 4, (4-2*a) % 5, (2-a) % 5) for a in range(5)}
                            if switch else
                            {(a, (4-2*a) % 5, 1, (1+2*a) % 5) for a in range(5)})
                assert splits == expected
            else:
                assert len(splits) == (125 if label == 'even' and not switch else 625)
                assert {z[1] for z in splits} == set(range(5))
            print(digit, label, len(splits), projected)


if __name__ == '__main__':
    run()
