N = int(input())
A = list(map(int, input().split()))
for i in range(N):
    A[i] = A[i] - (i + 1)
A.sort()
anssub = A[N // 2]
ans = sum(abs(A[i] - anssub) for i in range(N))
print(ans)
