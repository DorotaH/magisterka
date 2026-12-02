N = int(input())
X = list(map(int, input().split()))

min_X = min(X)
max_X = max(X)
ans = []
for i in range(min_X, 1 + max_X):
    score = [(X[j] - i) ** 2 for j in range(N)]
    ans.append(sum(score))

print(min(ans))
