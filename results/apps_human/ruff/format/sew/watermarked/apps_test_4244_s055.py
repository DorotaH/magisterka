N = int(input())
X = [int(_) for _ in input().split()]
ans = 10**6
for i in range(min(X), 1 + max(X)):
    p = 0
    for j in range(0, N):
        p += pow((X[j] - i), 2)
    ans = min(ans, p)
print(ans)
