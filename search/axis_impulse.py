"""Replay the root tests and normalized child forcings at five fixed windows."""
from search.punctured_square_class import hankel
from search.terminal_boundary_relation import BoundaryRelations, null
from search.terminal_prime_obstruction import formal_series


def matvec(rows, x, p):
    return tuple(sum(a*b for a, b in zip(row, x, strict=True)) % p for row in rows)


def lift(vectors, coordinates, rhs, p):
    """Recover one combination with the prescribed values of a linear map."""
    equations = [[column[i] for column in coordinates] + [-value] for i, value in enumerate(rhs)]
    for v in null(equations, len(vectors) + 1, p):
        if v[-1]:
            weights = [a * pow(v[-1], -1, p) % p for a in v[:-1]]
            return matvec(zip(*vectors), weights, p)
    return None


def divide_root(D, z, p):
    """Exact synthetic division in ascending coefficient order."""
    reverse = [D[-1]]
    for c in reversed(D[1:-1]):
        reverse.append((c + z * reverse[-1]) % p)
    assert (D[0] + z * reverse[-1]) % p == 0
    return reverse[::-1]


def replay(p, t, n):
    engine = BoundaryRelations(p)
    roots, N = engine.roots, engine.N
    A = hankel(engine, t, n)  # independent root sums, divided by N/2
    c = formal_series(N, t + 2*n - 2)
    assert all(A[i] == [v % p for v in c[t+i:t+i+n]] for i in range(n))
    V = [[pow(z, i, p) for i in range(n)] for z in roots]
    U = list(zip(*V))
    wide = null(A[:-1], n, p)
    images = [matvec(V, x, p) for x in wide]
    preimages = {z: lift(wide, images, [int(r == z) for r in roots], p) for z in roots}
    for z, coeffs in preimages.items():
        if coeffs is not None:
            assert matvec(V, coeffs, p) == tuple(int(w == z) for w in roots)
            assert matvec(A[:-1], coeffs, p) == (0,)*(n-1)
    x = preimages[1]
    assert x is not None
    rho = matvec(A, x, p)[-1]
    tests = []
    if t % 2 and n % 2:
        D = [(u-v) * pow(rho, -1, p) % p for u, v in zip((0,)+x, x+(0,), strict=True)]
        assert matvec([c[t+i:t+i+n+1] for i in range(n-1)], D, p) == (0,)*(n-2)+(1,)
        for z in roots:
            Q = divide_root(D, z, p)
            first, = matvec([A[0]], Q, p)
            derivative, = matvec([V[roots.index(z)]], Q, p)
            tests.append((first, derivative))
            assert (first == 0) == (preimages[z] is not None)
            if first == 0:
                v = tuple(w * pow(derivative, -1, p) % p for w in Q)
                assert v == preimages[z]
                assert matvec(A, v, p) == (0,)*(n-1)+(pow(derivative, -1, p),)
    # Read actual adjoints against each child Hankel rectangle, including
    # primitive feedback from the opposite coefficient half.
    square = null([[-v for v in u]+row for u, row in zip(U, A)], N+n, p)
    markers = [(s[-1], s[N-1]) for s in square]  # last coefficient, forcing at -1
    pairs = []
    for d in range(p):
        point = lift(square, markers, (1, d), p)
        if point is None:
            continue
        alpha, y = point[:N], point[N:]
        assert y[-1] == 1 and alpha[-1] == d and matvec(A, y, p) == matvec(U, alpha, p)
        inputs = []
        for i in (0, 1):
            j = (t+i) % 2
            own, other = y[j::2], y[1-j::2]
            m = len(A[i::2])
            start = (t+i+j)//2
            exponent = (t+i-j)//2
            forcing = []
            for r in roots:
                transported = sum(aj*z**i for aj, z in zip(alpha, roots) if z*z % p == r)
                feedback = 0
                if engine.index[r] in engine.primitive:
                    feedback = pow(engine.H, -1, p) * pow(r, exponent, p) * sum(
                        aj * pow(r, l, p) for l, aj in enumerate(other))
                forcing.append((transported-feedback) % p)
            assert matvec([c[start+l:start+l+len(own)] for l in range(m)], own, p) == matvec(U[:m], forcing, p)
            inputs.append(forcing[0])
        assert inputs == [(rho+d) % p, (rho-d) % p]
        pairs.append(tuple(inputs))
    signed = preimages[p-1]
    expected = range(p) if signed is None else (matvec(A, signed, p)[-1],)
    assert pairs == [((rho+d) % p, (rho-d) % p) for d in expected]
    print((p, t, n), 'last', x[-1], 'residual', rho, 'root tests (first, derivative)', tests,
          'parity inputs', pairs)
    return rho, tuple(z for z in roots if preimages[z] is not None), len(pairs)


if __name__ == '__main__':
    for case, expected in (
        ((3, 17, 3), (1, (1,), 3)),
        ((5, 2005, 259), (4, (1,), 5)),
        ((3, 3, 5), (2, (1, 2), 1)),
        ((5, 47, 21), (4, (1, 2), 5)),
        ((5, 312, 12), (0, (1,), 5)),
    ):
        result = replay(*case)
        assert result == expected
