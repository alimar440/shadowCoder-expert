"""Original exact integer primitives; self-test with an independent Fraction oracle."""
import argparse
from fractions import Fraction
from itertools import product
from math import isqrt
import random


def cross(a, b, c):
    return (b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0])


def on_segment(p, a, b):
    return (cross(a, b, p) == 0 and min(a[0], b[0]) <= p[0] <= max(a[0], b[0])
            and min(a[1], b[1]) <= p[1] <= max(a[1], b[1]))


def intersects(a, b, c, d):
    ab_c, ab_d = cross(a, b, c), cross(a, b, d)
    cd_a, cd_b = cross(c, d, a), cross(c, d, b)
    return (ab_c * ab_d < 0 and cd_a * cd_b < 0 or
            ab_c == 0 and on_segment(c, a, b) or
            ab_d == 0 and on_segment(d, a, b) or
            cd_a == 0 and on_segment(a, c, d) or
            cd_b == 0 and on_segment(b, c, d))


def tube_cost(a, b, scale=10):
    if not isinstance(scale, int) or scale < 0:
        raise ValueError('scale must be a nonnegative integer')
    return isqrt(scale * scale * ((a[0] - b[0]) ** 2 + (a[1] - b[1]) ** 2))


def oracle(a, b, c, d):
    # Solve a+t*(b-a)=c+s*(d-c) using rational parameters.
    u = (b[0] - a[0], b[1] - a[1])
    v = (d[0] - c[0], d[1] - c[1])
    w = (c[0] - a[0], c[1] - a[1])
    det = u[0] * v[1] - u[1] * v[0]
    if det:
        t = Fraction(w[0] * v[1] - w[1] * v[0], det)
        s = Fraction(w[0] * u[1] - w[1] * u[0], det)
        return 0 <= t <= 1 and 0 <= s <= 1

    def contains(p, start, end):
        parameters = []
        for axis in range(2):
            step = end[axis] - start[axis]
            if step:
                parameters.append(Fraction(p[axis] - start[axis], step))
            elif p[axis] != start[axis]:
                return False
        return not parameters or all(t == parameters[0] and 0 <= t <= 1 for t in parameters)

    return any((contains(a, c, d), contains(b, c, d), contains(c, a, b), contains(d, a, b)))


def self_test():
    points = list(product(range(3), repeat=2))
    count = 0
    for a, b, c, d in product(points, repeat=4):
        expected = oracle(a, b, c, d)
        assert intersects(a, b, c, d) == expected, (a, b, c, d)
        count += 1
    rng = random.Random(20261126)
    for _ in range(3000):
        a, b, c, d = [(rng.randrange(-160, 161), rng.randrange(-90, 91)) for _ in range(4)]
        result = intersects(a, b, c, d)
        assert result == oracle(a, b, c, d)
        assert result == intersects(c, d, b, a)
        shifted = [(p[0] + 1000, p[1] - 700) for p in (a, b, c, d)]
        assert result == intersects(*shifted)
        cost = tube_cost(a, b)
        squared = 100 * ((a[0] - b[0]) ** 2 + (a[1] - b[1]) ** 2)
        assert cost * cost <= squared < (cost + 1) ** 2
    assert tube_cost((0, 0), (3, 4)) == 50
    print(f'PASS: {count} exhaustive intersections, 3000 random/metamorphic cases; seed 20261126')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--self-test', action='store_true')
    args = parser.parse_args()
    if args.self_test:
        self_test()
    else:
        parser.print_help()
