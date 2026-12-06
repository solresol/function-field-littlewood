"""Which square completions pass the depth-six tall query? Exact F5 replay."""
from itertools import product

from search.fraction_free_block import COMPONENTS, check_boundary_plane, seed
from search.repeat_tall_covectors import certificates
from search.run_rank_experiments import oracle
from search.separating_suffix import endpoint, exterior_digit
from search.tall_axis_response import response
from search.terminal_boundary_relation import BoundaryRelations, basis
from search.terminal_prime_obstruction import formal_series


def reduce_mod_tall(row, tall):
    for pivot_row in tall:
        pivot = next(i for i, x in enumerate(pivot_row) if x)
        row = tuple((a - row[pivot]*b) % 5 for a, b in zip(row, pivot_row))
    return row


def forced_class(tall, s, query):
    """Enumerate the inner tall points and the two free square coordinates."""
    c, v1, v2, v3, v4 = query
    # Outer odd moments at roots 1,4, then inner moments at root 1.
    odd1, odd4 = 3*(v1-v4), 4*(v2-v3)
    e1, o1 = 3*(odd1+odd4) % 5, 3*(odd1-odd4) % 5
    lifts = []
    for weights in product(range(5), repeat=len(tall)):
        row = [sum(a*b for a, b in zip(weights, col)) % 5 for col in zip(*tall)]
        if (row[0], row[4]) != (c, o1):
            continue
        e2, e3 = [-2*pow(z, -s, 5)*row[z-1] for z in (2, 3)]
        u2, u3 = [-3*pow(z, s+1, 5)*row[z+3] for z in (2, 3)]
        # Opposite primitive inputs prescribe independent sum and difference.
        for u4, e4 in product(range(5), repeat=2):
            square_point = (4*c % 5, u2 % 5, u3 % 5, u4, e1, e2 % 5, e3 % 5, e4)
            if all(sum(square_point[i]*b[i+4] - square_point[i+4]*b[i]
                       for i in range(4)) % 5 == 0 for b in tall):
                lifts.append(reduce_mod_tall(square_point, tall))
    # The zero-query test certifies a trivial kernel before quotienting.
    (point,) = lifts
    return point


def exterior_check(initial, word, tall, square):
    """Check both child spaces independently in periodic forcing/residue coordinates."""
    q = initial
    state = seed(4, q, 8, formal_series(4, q+18))
    for u, v in word:
        state = exterior_digit(state, q, u, v)
        q = 2*q+u
    for plane, component in ((tall, (1, 1, 0)), (square, (1, 1, 1))):
        check_boundary_plane(state[COMPONENTS.index(component)], plane, (1, 2, 3, 4), 5)


def small_collision(engine):
    # The seven common relations of the November 1 collision include this tall.
    tall, invisible = engine.direct(64, 9, 8)
    assert not invisible and engine.direct(128, 9, 8) == (tall, 0)
    assert response(engine, 63, 8) == response(engine, 127, 8)
    # Columns of the one common quotient map in the (u4, moment1) chart.
    assert forced_class(tall, 63, (0,)*5) == (0,)*8
    columns = [forced_class(tall, 63, tuple(int(i == j) for i in range(5)))
               for j in range(5)]
    assert tuple(row[3] for row in columns) == (3, 2, 4, 1, 3)
    assert tuple(row[4] for row in columns) == (4, 3, 1, 4, 2)
    for s, line, slope in ((63, (1, 0), 2), (127, (0, 1), 4)):
        square, invisible = engine.direct(s+1, 9, 9)
        assert not invisible and basis(tall+square, 5) == square
        reduced = [reduce_mod_tall(row, tall) for row in square]
        assert basis([(row[3], row[4]) for row in reduced], 5) == (line,)
        _, projected = response(engine, 2*s, 17)
        assert projected == ((1, *(slope*z % 5 for z in engine.roots)),)
        # Original 18 Hankel rows, then two prescribed odd moments.
        # Unknowns are 17 polynomial coefficients and the two primitive forcings.
        t = 2*s+1
        rows = [[3*oracle('lai_sprang', 5, t+i+j) for j in range(17)]
                + [-pow(2, i, 5), -pow(3, i, 5)] for i in range(18)]
        rows += [[pow(z, j, 5) for j in range(17)]+[0, 0] for z in (1, 4)]
        rhs = [pow(4, i, 5) for i in range(18)] + [1, 0]
        if s == 63:
            x = (3,0,1,3,3,0,1,4,0,0,3,0,4,4,1,2,2,4,0)
            assert [sum(a*b for a,b in zip(row, x)) % 5 for row in rows] == rhs
        else:
            y = (4,1,3,1,0,2,4,2,1,1,4,4,4,2,1,1,3,2,4,1)
            assert all(sum(a*b for a,b in zip(y, col)) % 5 == 0 for col in zip(*rows))
            assert sum(a*b for a,b in zip(y, rhs)) % 5 == 2
        print('seed', s-1, 'square line', line, 'successor hyperplane', projected[0])


def run():
    engine = BoundaryRelations(5)
    small_collision(engine)
    repeat = (1, 1)
    turn = (0, 1)
    cases = (
        ("P", 126, 50, (repeat,), ((0,3,3,2,2), (1,3,2,3,2)), (0,1)),
        ("S", 62, 68, ((0,0),turn), ((3,1,1,4,4), (2,0,2,3,0)), (1,4)),
    )
    for name, initial, count, prefix, expected, line in cases:
        suffix = prefix + (turn, repeat, repeat, turn) + (repeat,)*6
        s, k = endpoint(initial, count, suffix)
        tall = engine.recursive(s+1, k+1, k)
        square = engine.recursive(s+1, k+1, k+1)
        assert len(tall) == 3 and len(square) == 4 and basis(tall+square, 5) == square
        assert len(basis([row[:4] for row in tall], 5)) == 3
        exterior_check(initial, (repeat,)*count + suffix, tall, square)
        assert forced_class(tall, s, (0,)*5) == (0,)*8
        columns = [forced_class(tall, s, tuple(int(i == j) for i in range(5)))
                   for j in range(5)]
        chart = (tuple(row[3] for row in columns), tuple(row[5] for row in columns))
        assert chart == expected and len(basis(chart, 5)) == 2
        extension = [reduce_mod_tall(row, tall) for row in square]
        assert basis([(row[3], row[5]) for row in extension], 5) == (line,)
        # Compare the pulled-back line equation with forward projection and
        # the matched tall and square annihilators of the actual predecessor.
        equation = tuple((line[1]*a - line[0]*b) % 5 for a,b in zip(*chart))
        _, projected = response(engine, 2*s, 2*k+1)
        (pair,) = certificates(engine, s, k)
        forcing, a, b = pair[16:]
        assert projected == basis([equation], 5) == basis([(forcing,a,b,-b,-a)], 5)
        scale = pow(next(x for x in pair[16:] if x), -1, 5)
        print(name, 'quotient map', chart, 'square line', line, 'matched rows',
              tuple(x*scale % 5 for x in pair[:16]), 'hyperplane', projected[0])


if __name__ == '__main__':
    run()
