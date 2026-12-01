3

import sys


def solve(a, b, c):
    ix, iy, iz = 3, 2, 1
    # sort
    if a > b:
        a, b = b, a
        ix, iy = iy, ix
    if a > c:
        a, c = c, a
        iz, iy = iy, iz
    if b > c:
        b, c = c, b
        iz, ix = ix, iz
    # solve
    x2 = a + (c - b)
    if x2 % 2 != 0:
        print("Impossible")
        return
    x = x2 // 2
    z = a - x
    y = c - x
    s = list(sorted([x, y, z]))
    if any(0 > n for n in s):
        print("Impossible")
        return
    if 1 < s.count(0):
        print("Impossible")
        return
    sol = [(ix, x), (iy, y), (iz, z)]
    sol.sort()
    print(sol[0][1], sol[1][1], sol[2][1])


a, b, c = [int(x) for x in sys.stdin.readline().strip().split()]
solve(a, b, c)
