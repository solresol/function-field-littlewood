"""Compare the relaxed square class with a single deleted Hankel equation."""
from search.repeat_square_line import reduce_mod_tall
from search.run_rank_experiments import oracle
from search.terminal_boundary_cover import determinant
from search.terminal_boundary_relation import BoundaryRelations, basis, null
from search.terminal_prime_obstruction import formal_series, rational_determinant
from search.wide_square_classes import ROOTS, class_relation


def hankel(engine, t, n):
    scale = pow(engine.H, -1, engine.p)
    coefficients = [scale * oracle('lai_sprang', engine.p, i) % engine.p
                    for i in range(t, t + 2*n - 1)]
    return [coefficients[i:i+n] for i in range(n)]


def marked_graph(engine, t, n, missing, marked, forcing_roots):
    """Direct (u,v,x[marked],residual) relation with row 'missing' omitted."""
    p = engine.p
    matrix = hankel(engine, t, n)
    equations = [[-pow(z, i, p) for z in forcing_roots] + row
                 for i, row in enumerate(matrix)]
    vectors = null(equations[:missing] + equations[missing+1:], len(forcing_roots)+n, p)
    images = []
    for vector in vectors:
        inputs, x = vector[:len(forcing_roots)], vector[len(forcing_roots):]
        moments = [sum(a * pow(z, j, p) for j, a in enumerate(x)) % p
                   for z in engine.roots]
        residual = sum(a*b for a, b in zip(vector, equations[missing])) % p
        images.append((*inputs, *moments, x[marked], residual))
    return basis(images, p)


def compare_f5(engine, s, h):
    """The outer tall has size (2h+2,2h+1) and starts at s+1."""
    t, n = 2*s+1, 4*h+3
    missing = n-1 if s % 2 == 0 else n-3
    square_start, tall_start = s//2+1, (s+1)//2+1
    base_tall = engine.recursive(square_start, h+1, h)
    inner_tall = engine.recursive(tall_start, h+1, h)
    wide = engine.recursive(s+1, 2*h+1, 2*h+2)
    graph = class_relation(s, base_tall, inner_tall, wide)

    # Calibrate the quotient with a separate direct solve on the inner block.
    local = marked_graph(engine, square_start, h+1, h, h, ROOTS)
    assert all(any(row[:8]) for row in local)
    intrinsic = []
    for row in graph:
        remainder = reduce_mod_tall((*row[5:], 0, 0), local)
        assert not any(remainder[:8])
        intrinsic.append((*row[:5], -remainder[8], -remainder[9]))
    direct = marked_graph(engine, t, n, missing, n-2, (3,))
    assert basis(intrinsic, 5) == direct
    directions = [row[5:] for row in direct if not any(row[:5])]
    if s % 2 == 0:
        assert not directions
    if (s, h) == (5, 2):
        assert direct == ((1,3,0,3,3,0,4), (0,0,0,0,0,1,1))
    print('start', t, 'size', n, 'deleted row', missing, 'query and class graph', direct)


def run():
    five = BoundaryRelations(5)
    # The two digits from the same (q,k)=(2,2), then repeats from the two
    # published size-eight seeds. The last two outer squares are singular.
    for s, h in ((5,2), (6,2), (126,8), (254,8)):
        compare_f5(five, s, h)
        if h == 8:
            assert len(basis(hankel(five, 2*s+1, 35), 5)) == 34

    # Independent dot-product certificates for the interior deletion.
    for p, x in ((5, (2,2,4,4,3,1,0,1,0,2,1)),
                 (3, (1,2,1,2,0,1,2,1,1,0,1))):
        engine = BoundaryRelations(p)
        assert all(sum(a * pow(z, j, p) for j, a in enumerate(x)) % p == 0
                   for z in engine.roots)
        rows = [sum(a*b for a, b in zip(row, x)) % p for row in hankel(engine, 11, 11)]
        assert rows == [0]*8 + [2,0,0]
        print('interior impulse', p, 'marked coefficient', x[9], 'residual', rows[8])

    # For x=(X^N-1)y, full column rank on these retained rows forces y=0.
    # These three integer minors cover every N <= the degree bound 10.
    for order, indices, expected in (
        (2, (0,1,2,3,4,5,6,7,10), -1536),
        (4, (0,1,3,5,6,7,10), 5),
        (8, (3,4,5), 1),
    ):
        c = formal_series(order, 31)
        minor = [[c[11+i+j+order] - c[11+i+j] for j in range(11-order)]
                 for i in indices]
        assert determinant(minor) == rational_determinant(minor) == expected
        print('root order', order, 'retained minor', expected)


if __name__ == '__main__':
    run()
