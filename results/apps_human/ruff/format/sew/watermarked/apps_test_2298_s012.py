import sys

input = sys.stdin.readline


def gcd(a, b):
    if a > b:
        a, b = b, a
    while 1:
        a, b = b % a, a
        if a == 0:
            return b


def solve(l, r, a, b, lcm):
    mx, d1 = max(a, b), l // lcm
    d2, lr = r // lcm, l % lcm
    rr, c = r % lcm, 0
    if lr > mx:
        c += lcm - lr
    else:
        c = c + (lcm - mx)
    if rr >= mx:
        c += rr - mx + 1
    c += (d2 - d1 - 1) * (lcm - mx)
    return c


for i in " " * int(input()):
    a, b, q = map(int, input().split())
    g = gcd(a, b)
    lcm, mx = a * b // g, max(a, b)
    for j in " " * q:
        l, r = map(int, input().split())
        print(solve(l, r, a, b, lcm), end=" ")
    print()
