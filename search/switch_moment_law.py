"""Parameter-uniform root-3 moment laws on the two fixed F5 geometries."""
from itertools import product

from search.wide_child_forcing import BoundaryRelations, basis, constraints, endpoint, null


def span(rows):
    rows = basis(rows, 5)
    return {tuple(sum(a*b for a, b in zip(weights, col)) % 5 for col in zip(*rows))
            for weights in product(range(5), repeat=len(rows))}


def project(rows, hidden):
    reduced = basis([tuple(row[i] for i in hidden) +
                     tuple(x for i, x in enumerate(row) if i not in hidden)
                     for row in rows], 5)
    return tuple(row[len(hidden):] for row in reduced if not any(row[:len(hidden)]))


def run():
    engine = BoundaryRelations(5)
    for digit in ((1, 0), (1, 1)):
        t, n = endpoint(126, 50, (digit, (0, 1), (1, 1), (1, 1)))
        s, k = (t//2+1)//2, n//4
        children = []
        for parity in (0, 1):
            def rows(u):
                return constraints(engine, s+1, k, s, *u[:2], u[2:], parity)
            zero = rows([0]*6)
            units = [rows([int(i == j) for i in range(6)]) for j in range(6)]
            children.append([r[:8]+[col[i][-1] for col in units]
                             for i, r in enumerate(zero)])
        # Independent substitution into the unsplit wide relation.
        wide = engine.recursive(s+1, k, k+1)
        direct = []
        for row in null(wide, 8, 5):
            _, u2, u3, u4, v1, v2, v3, v4 = row
            direct.append([v2, v3, -3*pow(2,s+1,5)*u2, -3*pow(3,s+1,5)*u3,
                           2*u4, -2*u4, 3*v1, 3*v4, 3*v4, 3*v1])
        combined = project(sum(children, []), (4, 5, 6, 7))
        assert combined == basis(direct, 5)
        laws = project(combined, (0, 2, 3))
        if digit == (1, 0):
            law = (1, 1, 4, 3, 3, 3, 3)
            assert laws == (law,)
            target = (0, 1, 0, 0, 0, 0, 0, 0) + law[1:]
            # Disjoint homogeneous row spaces make the lift unique even after
            # specializing the six parameters, including at zero forcing.
            homogeneous = [[r[:8] for r in child] for child in children]
            assert [len(basis(rows, 5)) for rows in homogeneous] == [4, 3]
            assert len(basis(sum(homogeneous, []), 5)) == 7
            even, odd = map(span, children)
            lifts = [r for r in even if tuple((x-y)%5 for x,y in zip(target,r)) in odd]
            assert len(lifts) == 1 and lifts[0][4:8] == (4, 4, 4, 2)
            print('switch even lift', lifts[0])
        else:
            assert laws == ()
        print(digit, 'projected equations in b,x,y,v1,v2,v3,v4', laws)


if __name__ == '__main__':
    run()
