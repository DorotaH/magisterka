n, d, k = map(int, input().split())
if 1 == n:
    print("NO")
    return
if 1 == k:
    if n == 2 and d == 1:
        print("YES")
        print(1, 2)
    else:
        print("NO")
    return
if n < 1 + d:
    print("NO")
    return
co, ans = 1, []
for i in range(1, 1 + d):
    ans.append((i, i + 1))
    co += 1


def dfs(r, dist, co):
    t = k - 2 if 2 <= r <= d else k - 1
    if n == co:
        return co
    for _ in range(t):
        if dist == d:
            return co
        if n == co:
            return co
        co = co + 1
        ans.append((r, co))
        co = dfs(co, dist + 1, co)
    return co


for i in range(2, 1 + d):
    co = dfs(i, max(i - 1, d - i + 1), co)
if co == n:
    print("YES")
    for j in ans:
        print(*j)
else:
    print("NO")
