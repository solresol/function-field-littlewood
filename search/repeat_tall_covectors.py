"""Recover the two repeat hyperplanes from the original child annihilators."""
from search.tall_axis_response import BoundaryRelations, endpoint, null, response


def certificates(engine, s, k):
    roots = engine.roots
    tall = engine.recursive(s + 1, k + 1, k)
    square = engine.recursive(s + 1, k + 1, k + 1)

    def equations(vector):
        a, b, c, d = (vector[i:i + 4] for i in (0, 4, 8, 12))
        forcing, first, second = vector[16:]
        # Free outer E_1,E_4 force beta=(first,second,-second,-first).
        beta = (first, second, -second, -first)
        output = [sum(z * weight for z, weight in zip(roots, beta)
                      if z*z % 5 == t) for t in roots]
        rows = [sum(x*y for x, y in zip(row, vector[:8])) for row in tall]
        rows += [sum(x*y for x, y in zip(row, vector[8:16])) for row in square]
        for i, t in enumerate(roots):
            feedback = 3 * pow(t, s, 5) if t in (2, 3) else 0
            fibre = [j for j, z in enumerate(roots) if z*z % 5 == t]
            rows.append(d[i] - feedback*a[i] - sum(output[j] for j in fibre))
            rows.append(b[i] - t*feedback*c[i] - sum(roots[j]*output[j] for j in fibre))
        # The root-4 input gives the forcing. At roots 2,3 the two
        # independent inputs must disappear after taking the child sum.
        return rows + [a[0] + 4*c[0] - forcing, a[3] + 2*c[3], a[3] + 3*c[3]]

    columns = [equations([int(i == j) for i in range(19)]) for j in range(19)]
    return null(list(zip(*columns)), 19, 5)


def run():
    engine = BoundaryRelations(5)
    repeat = (1, 1)
    suffix = ((0, 1), repeat, repeat)
    for name, initial, depth, prefix in (
        ("P", 126, 50, (repeat,) + suffix),
        ("S", 62, 68, ((0, 0), (0, 1)) + suffix),
    ):
        s, k = endpoint(initial, depth, prefix + suffix[:1])
        (row,) = certificates(engine, s, k)
        scale = pow(next(x for x in row[16:] if x), -1, 5)
        row = [x * scale % 5 for x in row]
        forcing, first, second = row[16:]
        equation = (forcing, first, second, -second % 5, -first % 5)
        _, projected = response(engine, 2*s, 2*k + 1)
        assert projected == (equation,)
        print(name, row[:8], row[8:16], equation)


if __name__ == "__main__":
    run()
