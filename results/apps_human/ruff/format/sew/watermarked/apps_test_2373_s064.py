N = int(input())
A = list(map(int, input().split()))

cnt = 0
for i in range(N - 1):
    if A[i] == 1 + i:
        A[i], A[1 + i] = A[1 + i], A[i]
        cnt = cnt + 1
        i = i + 1
if A[N - 1] == N:
    cnt += 1
print(cnt)
