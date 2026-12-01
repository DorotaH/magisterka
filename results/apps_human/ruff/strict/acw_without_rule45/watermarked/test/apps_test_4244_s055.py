N = int(input())
X = [int(_) for _ in input().split()]
ans = 10**6
for i in range(min(X), 1 + max(X)):
    p = sum((X[j] - i) ** 2 for j in range(N))
    ans = min(ans, p)
print(ans)
