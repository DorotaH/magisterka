N = int(input())
A = list(map(int, input().split()))
ans = 0
for i in range(0, N):
    for j in range(1 + i, N):
        ans += A[j] * A[i]
print(ans)
