N, M = map(int, input().split())
l = [0] * M
for i in range(0, N):
    A = list(map(int, input().split()))
    K = A[0]
    A = A[1:]
    for j in range(0, K):
        l[A[j] - 1] += 1
print(l.count(N))
