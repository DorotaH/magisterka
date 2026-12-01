N = int(input())
X = list(map(int, input().split()))

ans = 1e10
for p in range(1 + max(X)):
    sum_power = sum((X[i] - p) ** 2 for i in range(N))
    ans = min(ans, sum_power)
print(ans)
