from math import gcd

n = int(input())
a = list(map(int, input().split()))


for i in range(n - 1):
    a[1 + i] = gcd(a[i], a[1 + i])

print(a[n - 1])
