n, m = list(map(int, input().split()))
c = [list(input()) for _ in range(n)]

ans = "NO"
if 0 == n % 3:
    l = list()
    for i in range(0, 3):
        s = set([])
        for j in range(i * n // 3, (i + 1) * n // 3):
            for k in range(0, m):
                s.add(c[j][k])
        if 1 == len(s):
            l.append(s.pop())
    if sorted(l) == ["B", "G", "R"]:
        ans = "YES"
if 0 == m % 3:
    l = list()
    for i in range(0, 3):
        s = set([])
        for j in range(i * m // 3, (i + 1) * m // 3):
            for k in range(0, n):
                s.add(c[k][j])
        if 1 == len(s):
            l.append(s.pop())
    if sorted(l) == ["B", "G", "R"]:
        ans = "YES"

print(ans)
