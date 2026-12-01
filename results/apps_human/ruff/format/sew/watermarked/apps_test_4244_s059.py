N = int(input())
X = list(map(int, input().split()))

ans = float("inf")
for i in range(1, 1 + max(X)):
    tmp = 0
    for j in range(0, N):
        tmp += pow(X[j] - i, 2)
    ans = min(ans, tmp)
print(ans)
