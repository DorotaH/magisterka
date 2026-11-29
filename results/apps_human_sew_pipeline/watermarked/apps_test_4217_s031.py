N, M = map(int, input().split())
res = [0] * M

for  i in  range(0, N):
    K, *A=map(int, input().split())
    for j in range(K):
        res[A[j] - 1] += 1

cnt = 0
for  i in  range(0, M):
    cnt+=(N == res[i])

print(cnt)
