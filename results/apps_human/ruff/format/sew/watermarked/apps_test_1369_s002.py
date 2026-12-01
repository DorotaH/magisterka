#!/usr/bin/env python3

import sys, math

sys.setrecursionlimit(300_000)


def circumcenter(ax, ay, bx, by, cx, cy):
    d = (ax * (by - cy) + bx * (cy - ay) + cx * (ay - by)) * 2
    if d == 0:
        return (None, None)
    ux, uy = (
        (
            (ax * ax + ay * ay) * (by - cy)
            + (bx * bx + by * by) * (cy - ay)
            + (cx * cx + cy * cy) * (ay - by)
        )
        / d,
        (
            (ax * ax + ay * ay) * (cx - bx)
            + (bx * bx + by * by) * (ax - cx)
            + (cx * cx + cy * cy) * (bx - ax)
        )
        / d,
    )
    return (ux, uy)


def center(a, b, c, d, e, f):
    aa, bb = a * a, b * b
    cc, dd = c * c, d * d
    ee = e * e
    ff, tmp = f * f, 2 * (e - a) * (b - d) - 2 * (c - a) * (b - f)
    if tmp == 0:
        return (None, None)
    py = ((e - a) * (aa + bb - cc - dd) - (c - a) * (aa + bb - ee - ff)) / tmp
    if c == a:
        px = (2 * (b - f) * py - aa - bb + ee + ff) / (2 * (e - a))
    else:
        px = (2 * (b - d) * py - aa - bb + cc + dd) / (2 * (c - a))
    return (px, py)


def solve(N: int, x: "List[int]", y: "List[int]"):
    e = 10**-10

    def can(px, py, dis):
        for p in range(0, N):
            # d = (px - x[p]) ** 2 + (py - y[p]) ** 2
            d = math.hypot(px - x[p], py - y[p])
            if d > dis + e:
                return False
        return True

    ret = float("inf")
    for i in range(N):
        for j in range(1 + i, N):
            dx, dy = abs(x[i] - x[j]), abs(y[i] - y[j])
            # dis = (dx / 2) ** 2 + (dy / 2) ** 2
            px, py = (x[i] + x[j]) / 2.0, (y[i] + y[j]) / 2.0
            dis = math.hypot(px - x[i], py - y[i])
            if can(px, py, dis):
                ret = min(ret, dis)
    for i in range(N):
        for j in range(1 + i, N):
            for k in range(j + 1, N):
                px, py = circumcenter(x[i], y[i], x[j], y[j], x[k], y[k])
                # px, py = center(x[i], y[i], x[j], y[j], x[k], y[k])
                if not px:
                    continue
                # dis = (px - x[i]) ** 2 + (py - y[i]) ** 2
                dis = math.hypot(px - x[i], py - y[i])
                if can(px, py, dis):
                    ret = min(ret, dis)
    # print(ret ** 0.5)
    # print(math.sqrt(ret))
    print(ret)
    return


def main():
    def iterate_tokens():
        for line in sys.stdin:
            for word in line.split():
                yield word

    tokens = iterate_tokens()
    N = int(next(tokens))  # type: int
    x = [int()] * (N)  # type: "List[int]"
    y = [int()] * (N)  # type: "List[int]"
    for i in range(N):
        x[i] = int(next(tokens))
        y[i] = int(next(tokens))
    solve(N, x, y)


def __starting_point():
    main()


__starting_point()
