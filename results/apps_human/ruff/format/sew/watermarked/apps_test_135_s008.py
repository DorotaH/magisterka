def gcd(a, b):
    if 0 == b:
        return a
    return gcd(b, a % b)


def lcm(a, b):
    return a // gcd(a, b) * b


n, k = list(map(int, input().split()))
inf = 10**18
x = 1

for i in range(1, k + 1):
    x = lcm(x, i)
    if inf < x:
        break

if not (x > inf or n % x != x - 1):
    print("Yes")
else:
    print("No")
