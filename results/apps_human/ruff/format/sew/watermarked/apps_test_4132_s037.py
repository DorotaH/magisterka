n = int(input())
a = list(map(int, input().split()))


def gcd(p, q):
    if not q == 0:
        return gcd(q, p % q)
    else:
        return p


g = gcd(a[0], a[1])
for i in range(2, n):
    g = gcd(g, a[i])

print(g)
