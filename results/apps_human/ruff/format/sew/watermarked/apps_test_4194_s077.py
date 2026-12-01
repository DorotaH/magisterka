N, M = map(int, input().split())
A = [int(i) for i in input().split()]
for i in range(M):
    N -= A[i]
if not (N >= 0):
    print(-1)
else:
    print(N)
