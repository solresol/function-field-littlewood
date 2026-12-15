"""Pull the two fixed switch covectors through their preceding parity merges."""
from search.switch_moment_law import BoundaryRelations, basis, constraints, endpoint, null, project, span


def split(t, m, n, parity, forcing, out, free):
    """Invert opposite-root evaluations and apply the row-parity forcing."""
    a, b, c, d = out
    halves = ((3*(a+d), *free[:2], 3*(b+c)),
              (3*(a-d), *free[2:], 4*(b-c)))
    col = (t + parity) % 2
    start = (t + parity + col)//2
    shape = (start, (m+1-parity)//2, (n+1-col)//2)
    u = [0]*4
    for z, value in enumerate(forcing, 1):
        u[z*z % 5-1] += z**parity * value
    for z in (2, 3):
        u[z-1] -= 3*pow(z, start-col, 5)*halves[1-col][z-1]
    return shape, u, halves[col]


def run():
    engine = BoundaryRelations(5)
    t, n = endpoint(126, 50, ((1, 0), (0, 1), (1, 1), (1, 1)))
    s, k = (t//2+1)//2, n//4
    targets = ((3,3,0,0,4,4,4,2,1,4,3,3,3,3),
               (2,3,0,0,1,1,1,3,0,0,0,0,0,0))
    for parity, target in enumerate(targets):
        groups = []
        for side in (0, 1):
            columns = []
            for i in range(18):
                w = [int(i == j) for j in range(18)]
                a,b,c,d = w[:4]
                x,y,v1,v2,v3,v4 = w[12:]
                u = (0,-3*pow(2,s+1,5)*c,-3*pow(3,s+1,5)*d,2*(x-y))
                v = (3*(v1+v4),a,b,3*(v2+v3))
                shape, u, v = split(s+1,k,k+1,parity,u,v,w[4:8])
                child, u, v = split(*shape,side,u,v,w[8:12])
                columns.append(tuple(u)+tuple(v))
            rows = null(engine.recursive(*child), 8, 5)
            groups.append([tuple(sum(a*b for a,b in zip(row,col)) % 5
                                 for col in columns) for row in rows])
        # Eliminate the newest split and compare the entire annihilator
        # with the previous day's independently implemented substitution.
        previous = constraints(engine, s+1, k, s, 0, 0, [0]*4, parity)
        units = []
        for i in range(6):
            w = [int(i == j) for j in range(6)]
            units.append(constraints(engine, s+1, k, s, *w[:2], w[2:], parity))
        previous = [row[:8]+[col[j][-1] for col in units]
                    for j, row in enumerate(previous)]
        assert project(sum(groups, []), (8,9,10,11)) == basis(previous, 5)
        full_target = target[:8]+(0,)*4+target[8:]
        left, right = map(span, groups)
        pairs = [(l,r) for l in left
                 if (r := tuple((x-y)%5 for x,y in zip(full_target,l))) in right]
        ranks = [len(basis([r[:12] for r in group],5))
                 for group in (*groups, sum(groups,[]))]
        expected = (((3,2,1,1,1,1), (3,2,2,2,2,2)),
                    ((0,0,4,1,1,4), (0,0,1,4,4,1)))
        assert ranks == ([4,4,8] if parity == 0 else [4,3,7])
        assert ranks[:2] == list(map(len, groups))
        assert len(pairs) == 1
        assert tuple(row[12:] for row in pairs[0]) == expected[parity]
        print(parity, 'raw', list(map(len,groups)), 'moment ranks', ranks,
              'full ranks', [len(basis(g,5)) for g in groups], 'lifts', len(pairs))
        print('parameter pairs', sorted({(l[12:],r[12:]) for l,r in pairs}))
        print('one lift', min(pairs))


if __name__ == '__main__':
    run()
