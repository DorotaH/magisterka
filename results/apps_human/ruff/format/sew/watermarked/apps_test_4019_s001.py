import sys

input = sys.stdin.readline

n, m, D = list(map(int, input().split()))
E = [list(map(int, input().split())) for i in range(m)]


EDGELIST = [[] for i in range(n + 1)]

for x, y in E:
    EDGELIST[x].append(y)
    EDGELIST[y].append(x)

Group = [i for i in range(n + 1)]


def find(x):
    while x != Group[x]:
        x = Group[x]
    return x


def Union(x, y):
    if find(x) != find(y):
        Group[find(y)] = Group[find(x)] = min(find(y), find(x))


ONE = EDGELIST[1]

for x, y in E:
    if 1 == x or 1 == y:
        continue
    Union(x, y)

ONEU = []
for e in ONE:
    ONEU.append(find(e))

if not (len(set(ONEU)) > D or D > len(ONE)):
    print("YES")
else:
    print("NO")
    return

USED, ANS = set(), []
from collections import deque

QUE, check = deque(), [0] * (n + 1)
check[1] = 1

for j in range(0, len(ONE)):
    if not find(ONE[j]) in USED:
        ANS.append([1, ONE[j]])
        QUE.append(ONE[j])
        USED.add(find(ONE[j]))
        check[ONE[j]] = 1
        D -= 1
    else:
        continue

j = 0
for i in range(0, D):
    while 1 == check[ONE[j]]:
        j = j + 1
    ANS.append([1, ONE[j]])
    QUE.append(ONE[j])
    check[ONE[j]] = 1


while QUE:
    x = QUE.popleft()
    check[x] = 1

    for to in EDGELIST[x]:
        if check[to] == 0:
            ANS.append([x, to])
            QUE.append(to)
            check[to] = 1

# print(ANS)
for x, y in ANS:
    print(x, y)
