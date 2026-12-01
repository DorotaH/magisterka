N = int(input())
X = list(map(int, input().split()))

ans = float("inf")
for i in range(1, 1 + max(X)):
    tmp = sum(pow(X[j] - i, 2) for j in range(N))
    ans = min(ans, tmp)
print(ans)
