M = 10**9 + 7
k = int(input())
n = len(input())
a = t = pow(26, k, M)
for i in range(1, k + 1):
    t = 25 * t * (i + n - 1) * pow(26 * i, -1, M) % M
    a += t
print(a % M)
