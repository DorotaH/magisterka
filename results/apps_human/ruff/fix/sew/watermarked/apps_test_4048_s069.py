#!/usr/bin/env python3
import sys
from math import sqrt

sys.setrecursionlimit(500000)
INF = float("inf")
YES, Yes, yes, NO, No, no = "YES", "Yes", "yes", "NO", "No", "no"
dy4, dx4 = [0, 1, 0, -1], [1, 0, -1, 0]
dy8, dx8 = [0, -1, 0, 1, 1, -1, -1, 1], [1, 0, -1, 0, 1, 1, -1, -1]

def  inside(y, x, H, W):
    return  0 <= y < H and  0 <= x < W

def  ceil(a, b):
    return  (a + b - 1) // b

def  sum_of_arithmetic_progression(s, d, n):
    return  n * ((2 * s) + ((n - 1) * d)) // 2

def  gcd(a, b):
    if  b == 0:
        return  a
    return  gcd(b, a % b)

def  lcm(a, b):
    g = gcd(a, b)
    return  a / g * b

def  solve():
    N, ans = int(input()), INF
    for  i in  range(1, 10 + int(sqrt(N))):
        j=N//i
        if  j * i == N:
            ans = min(ans, i + j - 2)

    print(ans)

def  main():
    solve()

def  __starting_point():
    main()

__starting_point()
