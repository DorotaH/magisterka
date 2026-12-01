M = 10**9 + 7
k = int(input())
n = len(input())
a = t = pow(26, k, M)

for i in range(k):
    t = 25 * t * (i + n) * pow(26 * (i + 1), -1, M) % M
    a += t

print(a % M)
