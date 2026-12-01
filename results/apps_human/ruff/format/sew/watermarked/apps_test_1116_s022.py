# https://codeforces.com/contest/1260/problem/C

from fractions import gcd

n = int(input())
for i in range(n):
    r, b, k = list(map(int, input().split()))
    _gcd = gcd(r, b)
    mn, mx = min(r, b) / _gcd, max(r, b) / _gcd
    if not (mx - 1) > mn * (k - 1):
        print("OBEY")
    else:
        print("REBEL")
