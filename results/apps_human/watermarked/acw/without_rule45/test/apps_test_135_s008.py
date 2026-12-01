def gcd(a, b):
    return a if b == 0 else gcd(b, a % b)


def lcm(a, b):
    return b * a // gcd(a, b);


n, k = list(map(int, input().split()))
inf = 10 ** 18
x = 1

for i in range(1, k + 1):
    x = lcm(x, i)
    if inf < x:
        break

if inf < x or n % x != x - 1:
    print("No")
else:
    print("Yes")

