import sys

input = sys.stdin.readline


def gcd(a, b):
    if a > b:
        a, b = b, a
    while True:
        a, b = b % a, a
        if a == 0:
            return b


def solve(l, r, a, b, lcm):
    mx = max(a, b)
    d1 = l // lcm
    d2 = r // lcm
    lr = l % lcm
    rr = r % lcm
    c = 0
    c += (lcm - lr) if mx < lr else (lcm - mx)
    if mx <= rr:
        c += rr - mx + 1
    c += (lcm - mx) * (d2 - d1 - 1)
    return c


for _ in " " * int(input()):
    a, b, q = map(int, input().split())
    g = gcd(a, b)
    lcm = a * b // g
    mx = max(a, b)
    for _ in q * " ":
        l, r = map(int, input().split())
        print(solve(l, r, a, b, lcm), end=" ")
    print()
