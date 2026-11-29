n, k = list(map(int, input().split()))
a = list(map(int, input().split()))


def gcd(a, b):
    return a if (b == 0) else gcd(b, a % b)


g = 0

for i in a:
    g = gcd(g, i)

res = set()
for i in range(0, g * k, g):
    res.add(i % k)

print(" \n" + str(len(res)) + " ".join(map(str, sorted(res))))
