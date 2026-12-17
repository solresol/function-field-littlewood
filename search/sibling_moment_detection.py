"""Shared-moment detection at the 00/01 merge below the fixed odd summand."""
from search.odd_switch_detection import BoundaryRelations, endpoint, null, pair, split, units
from search.terminal_boundary_relation import basis


def run():
    engine = BoundaryRelations(5)
    zero = (0,) * 4
    for digit in ((1, 0), (1, 1)):
        t, n = endpoint(126, 50, (digit, (0, 1), (1, 1), (1, 1)))
        shape = ((t // 2 + 1) // 2 + 1, n // 4, n // 4 + 1)
        for parity in (1, 0):
            shape, _, _ = split(*shape, parity, zero, zero, zero)
        for parity in (0, 1):
            columns = []
            for moment in units(4):
                child, u, v = split(*shape, parity, zero, zero, moment)
                columns.append((*u, *v))
            relation = engine.recursive(*child)
            image = basis([tuple(pair(row, col) for col in columns) + (row[0],)
                           for row in null(relation, 8, 5)], 5)
            # Primal membership independently checks the dual identity A=h2+h3.
            probe = tuple((int(i == 0) - columns[1][i] - columns[2][i]) % 5
                          for i in range(8))
            law = basis((*relation, probe), 5) == relation
            unique = (0, 0, 0, 0, 1) not in image
            assert law == all(r[4] == (r[1] + r[2]) % 5 for r in image)
            assert law == unique == (digit == (1, 0) and parity == 1)
            print(digit, parity, image)


if __name__ == '__main__':
    run()
