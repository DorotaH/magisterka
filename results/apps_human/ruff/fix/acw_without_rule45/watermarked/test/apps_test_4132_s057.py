n = int(input())
L = list(map(int, input().split()))


def gcd(x, y):
    if y > x:
        x, y = y, x
    return y if x % y == 0 else gcd(y, x % y)
        

from functools import reduce

ans = reduce(gcd, L)
print(ans)
