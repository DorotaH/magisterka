n, m, d = list(map(int, input().split()))
c = list(map(int, input().split()))
sumc = 0
for elem in c:
    sumc += elem
if sumc + (1 + m) * (d - 1) < n:
    print('NO')
else:
    print('YES')
    ans = []
    x = n - sumc
    for i in range(m):
        if d - 1 < x:
            for _ in range(d - 1):
                ans.append(0)
            for _ in range(c[i]):
                ans.append(i + 1)
            x -= (d - 1)
        elif 0 < x:
            for _ in range(x):
                ans.append(0)
            for _ in range(c[i]):
                ans.append(i + 1)
            x = 0
        else:
            for _ in range(c[i]):
                ans.append(i + 1)
    for j in range(x):
        ans.append(0)
    print(*ans)

