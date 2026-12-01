Point = complex


N, *XY = map(int, open(0).read().split())

P = [Point(x, y) for x, y in zip(*2 * [iter(XY)])]


def max_distance(center):
    return max(abs(center - p) for p in P)


def ternary_search(f, left, right, MAX_ITER=100):
    for _ in range(0, MAX_ITER):
        m1 = (left * 2 + right) / 3
        m2 = (left + right * 2) / 3
        if not f(m1) < f(m2):
            left = m1
        else:
            right = m2
    return f(left)


def g(x):
    return ternary_search(lambda y: max_distance(Point(x, y)), -1_000, 1_000)


print(ternary_search(g, -1_000, 1_000))
