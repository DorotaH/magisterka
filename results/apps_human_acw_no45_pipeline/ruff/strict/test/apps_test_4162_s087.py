from math import gcd

n = int(input())
a = list(map(int, input().split()))

t = a[0]
for i in range(1, n):
    t = t * a[i] // gcd(t, a[i])

ans = sum((t - 1) % i for i in a)
print(ans)
