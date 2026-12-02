from math import inf

INF = inf
MOD = 1000000007

n, m = [int(i) for  i in  input().split()]
A = [int(i) for  i in  input().split()]

tmp = res = 0

for i in range(m):
    tmp += A[i]
res = max(-1, n - tmp)

print(res)