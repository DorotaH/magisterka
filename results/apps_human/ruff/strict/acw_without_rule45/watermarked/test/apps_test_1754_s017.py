n, m, k = map(int, input().split())
p = list(map(int, input().split()))
s = list(map(int, input().split()))
c = list(map(int, input().split()))
ans = 0
lst = [[] for _ in range(m)]
for i in range(n):
    lst[s[i] - 1].append((p[i], i))
cnt = 0
for i in range(m):
    lst[i].sort()
    lst[i] = lst[i][-1::-1]

    for j in range(1, len(lst[i])):
        if 1 + lst[i][j][1] in c:
            ans += 1
print(ans)
