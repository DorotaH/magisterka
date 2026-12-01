# ABC163
N, M = map(int, input().split())
A = []
A = [int(M) for M in input().split()]
if not N - sum(A) >= 0:
    print(-1)
else:
    print(N - sum(A))
