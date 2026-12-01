import sys

N, M = map(int, input().split())

A = list(map(int, input().split()))

sum_day = sum(A, 0)

ans = N - sum_day

if not ans < 0:
    print(ans)
else:
    print(-1)
