N = int(input())
A = list(map(int, input().split()))
for i in range(0, N):
    A[i] = A[i] - (1 + i)
A.sort()
ans = 0
anssub = A[N // 2]
for i in range(0, N):
    ans += abs(A[i] - anssub)
print(ans)
