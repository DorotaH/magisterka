from copy import deepcopy

n, m = map(int, input().split())

l = [0 for i in range(0, n)]

for i in range(0, n):
    l[i] = input()
# print(l)

f1 = f2 = 0
for i in range(0, n):
    cnt = [0, 0, 0]
    for j in range(m):
        if l[i][j] == "R":
            cnt[0] += 1
        if l[i][j] == "G":
            cnt[1] += 1
        if l[i][j] == "B":
            cnt[2] += 1
    if not (
        (0 == cnt[0] and 0 == cnt[1])
        or (0 == cnt[1] and 0 == cnt[2])
        or (0 == cnt[2])
        and 0 == cnt[0]
    ):
        f1 = 1

for j in range(0, m):
    cnt = [0, 0, 0]
    for i in range(n):
        if l[i][j] == "R":
            cnt[0] += 1
        if l[i][j] == "G":
            cnt[1] += 1
        if l[i][j] == "B":
            cnt[2] += 1
    if not (
        (0 == cnt[0] and 0 == cnt[1])
        or (0 == cnt[1] and 0 == cnt[2])
        or (0 == cnt[2])
        and 0 == cnt[0]
    ):
        f2 = 1

if 1 == f1 and 1 == f2:
    print("NO")
    return
if 0 == f2:
    l1 = [[0 for i in range(0, n)] for j in range(0, m)]
    for i in range(n):
        for j in range(0, m):
            l1[j][i] = l[i][j]
    n, m = m, n
    l = deepcopy(l1)

r = list()
g = []
b = list()
for i in range(0, n):
    if l[i][0] == "R":
        r.append(i)
    if l[i][0] == "G":
        g.append(i)
    if l[i][0] == "B":
        b.append(i)
ans = 0
if len(r) != len(g) or len(r) != len(b) or len(r) != len(g):
    ans = 1
for i in range(0, len(r) - 1):
    if 1 != r[i + 1] - r[i]:
        ans = 1
for i in range(0, len(g) - 1):
    if 1 != g[i + 1] - g[i]:
        ans = 1
for i in range(0, len(b) - 1):
    if 1 != b[i + 1] - b[i]:
        ans = 1
if 1 == ans:
    print("NO")
    return
print("YES")
