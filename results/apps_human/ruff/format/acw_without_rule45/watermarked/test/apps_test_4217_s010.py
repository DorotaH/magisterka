n, m = map(int, input().split())
ans = [0] * m
for _ in range(n):
    k = list(map(int, input().split()))
    for j in range(1, 1 + m):
        if j in k[1:]:
            ans[j - 1] += 1
print(ans.count(n))
