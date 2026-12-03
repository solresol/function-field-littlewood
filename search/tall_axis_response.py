"""Project the F5 tall child to (root-3 forcing, four parent moments)."""
from itertools import product

from search.separating_suffix import endpoint
from search.terminal_boundary_relation import BoundaryRelations, basis, null


def response(engine, s, k):
    tall = engine.recursive(s + 1, k + 1, k)
    images = []
    for row in null([[v[0] for v in tall]], len(tall), 5):
        u1, u2, u3, c, *odd = [
            sum(a*b for a, b in zip(row, col)) % 5 for col in zip(*tall)
        ]
        assert u1 == 0
        # u_z = -3 z^s E_z at primitive roots. E_1,E_4 are free.
        images.append((c, odd[0], 2*odd[3], 3*odd[3], 4*odd[0],
                       -2*u2*pow(2, -s, 5), -2*u3*pow(3, -s, 5),
                       odd[1], odd[2]))
    images.extend(((0,1,0,0,1,0,0,0,0), (0,0,1,1,0,0,0,0,0)))
    graph = basis(images, 5)
    # Read back all boundary points by combining tall basis rows directly.
    # This shares the rectangle recurrence, but avoids nullspace projection.
    points = set()
    for weights in product(range(5), repeat=len(tall)):
        u = [sum(a*b for a, b in zip(weights, col)) % 5 for col in zip(*tall)]
        if u[0]:
            continue
        for e1, e4 in product(range(5), repeat=2):
            even = [e1, -2*u[1]*pow(2, -s, 5), -2*u[2]*pow(3, -s, 5), e4]
            odd = u[4:]
            moments = [even[z*z % 5-1] + z*odd[z*z % 5-1] for z in engine.roots]
            points.add(tuple(x % 5 for x in [u[3], *moments, *even[1:3], *odd[1:3]]))
    assert len(points) == 5**len(graph) and basis(points, 5) == graph
    return graph, basis(null([r[:5] for r in graph], 5, 5), 5)


def run():
    engine = BoundaryRelations(5)
    repeat = (1,1)
    suffix = ((0,1), repeat, repeat)
    for name, initial, n, prefix in (
        ("P", 126, 50, (repeat,) + suffix),
        ("S", 62, 68, ((0,0),(0,1)) + suffix),
    ):
        s, k = endpoint(initial, n, prefix + suffix[:1])
        for depth in range(2):
            graph, equations = response(engine, s, k)
            print(name, depth, equations)
            for query in ((3,3,4,0,0), (4,3,4,4,0)):
                split = [0]*4
                rem = list(query)
                for row in graph:
                    pivot = next(i for i,x in enumerate(row) if x)
                    assert pivot < 5
                    weight = rem[pivot]
                    rem = [(x-weight*y)%5 for x,y in zip(rem,row)]
                    split = [(x+weight*y)%5 for x,y in zip(split,row[5:])]
                print(query, None if any(rem) else split)
            s, k = 2*s, 2*k+1


if __name__ == "__main__":
    run()
