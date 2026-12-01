n, m, k = map(int, input().split())
chats = list()
for i in range(0, m):
    chats.append([set(), 0])
emps = [0] * n
for i in range(0, n):
    e = list(map(int, input().split()))
    for j in range(0, m):
        if 1 == e[j]:
            chats[j][0].add(i)

for i in range(0, k):
    x, y = map(int, input().split())
    x -= 1
    y -= 1
    chats[y][1] += 1
    emps[x] -= 1

for i in chats:
    for j in i[0]:
        emps[j] += i[1]

for i in range(0, n):
    print(emps[i], end=" ")
