n = int(input())
A = list(map(int, input().split()))

ans = 0
for i in range(0, n):
    for j in range(0, n):
        if j == i:
            continue
        ans = max(ans, abs(A[i] - A[j]))
print(ans)
