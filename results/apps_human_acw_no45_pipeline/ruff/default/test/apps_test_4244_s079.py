N = int(input())
X = list(map(int, input().split()))
X.sort()

ans = 10**1000
for p in range(X[0], X[-1] + 1):
    tmp = sum((x - p) ** 2 for x in X)
    ans = min(ans, tmp)
print(ans)
