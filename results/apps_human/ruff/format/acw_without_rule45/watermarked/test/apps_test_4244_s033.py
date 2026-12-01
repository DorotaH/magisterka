N = int(input())
X = list(map(int, input().split()))
MIN = 100**3

for i in range(min(X), 1 + max(X)):
    ans = sum(((X[j] - i) ** 2) for j in range(N))
    MIN = min(MIN, ans)
print(MIN)
