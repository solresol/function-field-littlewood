"""Intersect the switch probe plane with the three preceding sibling constraints."""
from search.odd_switch_detection import BoundaryRelations, endpoint, null, pair, split, units
from search.terminal_boundary_relation import basis


def run():
    engine = BoundaryRelations(5)
    t, n = endpoint(126, 50, ((1, 0), (0, 1), (1, 1), (1, 1)))
    start = (t // 2 + 1) // 2 + 1
    path = (1, 0, 1)

    def trace(vector):
        a, b, c, d, x, y, *out = vector[:10]
        u = (0, -3*pow(2, start, 5)*c, -3*pow(3, start, 5)*d, 2*(x-y))
        v = (3*(out[0]+out[3]), a, b, 3*(out[1]+out[2]))
        shape = (start, n//4, n//4+1)
        siblings = []
        for j, parity in enumerate(path):
            free = vector[10+4*j:14+4*j]
            other, p, q = split(*shape, 1-parity, u, v, free)
            siblings.append((other, (*p, *q)))
            shape, u, v = split(*shape, parity, u, v, free)
        h, s = vector[-2:]
        residual = tuple((i-j) % 5 for i,j in zip((*u,*v), (h+s,h,0,0,0,0,-h,0)))
        return siblings, residual

    columns = [trace(w) for w in units(24)]
    equations = list(zip(*(r for _, r in columns)))
    for level in (2, 1, 0):
        shape = columns[0][0][level][0]
        relation = engine.recursive(*shape)
        for row in null(relation, 8, 5):
            equations.append(tuple(pair(row, branch[level][1]) for branch,_ in columns))
        lifts = null(equations, 24, 5)
        assert basis([w[-2:] for w in lifts], 5) == ((0, 1),)
        for w in lifts:
            siblings, residual = trace(w)
            assert not any(residual)
            for child, point in siblings[level:]:
                rows = engine.recursive(*child)
                assert basis((*rows, point), 5) == rows

    # Homogenize the recorded switch parameters by x.
    for i, coefficient in enumerate((2, 3, 4, 2, 0), start=5):
        equations.append(tuple(w[i] - coefficient*w[4] for w in units(24)))
    lifts = null(equations, 24, 5)
    assert basis([(w[4], *w[-2:]) for w in lifts], 5) == ((1, 0, 2),)
    # Verify a normalized surviving lift directly against all three primal spaces.
    witness = (3,1,2,1, 1,2,3,4,2,0, 1,1,4,4, 0,0,0,0, 0,0,0,0, 0,2)
    siblings, residual = trace(witness)
    assert not any(residual)
    for child, point in siblings:
        rows = engine.recursive(*child)
        assert basis((*rows, point), 5) == rows

    # Independently include the outer square, using its original boundary map.
    def square_point(w):
        a,b,c,d,x,y,v1,v2,v3,v4 = w[:10]
        return (0, -3*pow(2,start-1,5)*a, -3*pow(3,start-1,5)*b, x+y,
                3*(v1-v4), c, d, 4*(v2-v3))

    square = engine.recursive(start, n//4, n//4)
    for row in null(square, 8, 5):
        equations.append(tuple(pair(row, square_point(w)) for w in units(24)))
    lifts = null(equations, 24, 5)
    assert all(not w[4] and not any(w[-2:]) for w in lifts)
    print("Three siblings give (h,s)=(0,2x); adding the square forces x=0.")


if __name__ == "__main__":
    run()
