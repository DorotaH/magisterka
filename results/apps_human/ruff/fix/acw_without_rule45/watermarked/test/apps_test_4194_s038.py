from math import inf

INF = inf
MOD = 1000000007

n, m = [int(i) for i in input().split()]
A = [int(i) for i in input().split()]

res = 0

tmp = sum(A[i] for i in range(m))
res = max(-1, n - tmp)

print(res)
