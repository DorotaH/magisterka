n = int(input())
a = list(map(int, input().split()))


def gcd(p, q):
    return p if q == 0 else gcd(q, p % q)


g = gcd(a[0], a[1])
for i in range(2, n):
    g = gcd(g, a[i])

print(g)
