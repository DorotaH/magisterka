N, M = map(int, input().split())
res = [0] * M

for _ in range(N):
    K, *A = map(int, input().split())
    for j in range(K):
        res[A[j] - 1] += 1

cnt = sum((res[i] == N) for i in range(M))
print(cnt)
