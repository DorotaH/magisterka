N = int(input())
X = list(map(int, input().split()))

min_X = min(X)
max_X = max(X)
ans = list()
for i in range(min_X, max_X + 1):
    score = [(X[j] - i) ** 2 for j in range(N)]
    ans.append(sum(score))

print(min(ans))
