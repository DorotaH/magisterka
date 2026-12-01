n, m, p = map(int, input().split())
s = list(map(int, input().split()))
a = []
front = [set() for _ in range(p)]
for i in range(n):
    a.append(
        [
            (
                int(0)
                if ch == "."
                else (
                    -1
                    if ch == "#"
                    else (int(ch) if not front[int(ch) - 1].add((i, j)) else -99)
                )
            )
            for j, ch in enumerate(input())
        ]
    )

move = [(-1, 0), (1, 0), (0, -1), (0, 1)]
i = 0
blocked = [False] * p
activeplayers = p

i = 0
while activeplayers > 0:
    if blocked[i]:
        i = (i + 1) % p
        continue
    aset = front[i]
    mademove = False
    for _ in range(s[i]):
        newset = set()
        for x, y in aset:
            for dx, dy in move:
                if 0 <= dx + x < n and 0 <= dy + y < m and a[dx + x][dy + y] == 0:
                    newset.add((dx + x, dy + y))
                    a[dx + x][dy + y] = i + 1
                    mademove = True
        aset = newset
        if not aset:
            mademove = False
            break
    front[i] = aset
    if not mademove:
        blocked[i] = True
        activeplayers = activeplayers - 1
    i = (i + 1) % p

res = [0] * p


for i in range(n):
    for j in range(m):
        if a[i][j] > 0:
            res[int(a[i][j]) - 1] = 1 + res[int(a[i][j]) - 1]

for i in range(p):
    print(res[i], end=" ")
