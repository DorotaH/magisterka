n, L = int(input()), list(map(int, input().split()))


def gcd(x, y):
    if y > x:
        x, y = y, x
    if not x % y == 0:
        return gcd(y, x % y)
    else:
        return y


from functools import reduce

ans = reduce(gcd, L)
print(ans)
