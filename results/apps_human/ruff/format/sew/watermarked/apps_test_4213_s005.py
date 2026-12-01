N = int(input())
A = list(map(int, input().split()))

ans = 0
for i in range(0, N):
    for j in range(0, N):
        if j == i:
            continue
        ans = max(ans, abs(A[i] - A[j]))

print(ans)
