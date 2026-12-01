import math
import sys

# imgur.com/Pkt7iIf.png

# n, m = map(int, input().split())
# n = int(input())
# d = list(map(int, input().split()))

n = int(input())
dicn = [{} for _ in range(10**6)]
maxv = set()

v = {"a", "e", "i", "o", "u"}
for _ in range(n):
    t = input()
    c = 0
    lv = ""
    for l in t:
        if l in v:
            c += 1
            lv = l

    if lv in dicn[c - 1]:
        dicn[c - 1][lv].append(t)
    else:
        dicn[c - 1][lv] = [t]
    maxv.add(c)

maxv = sorted(list(maxv))

first = [[] for _ in range(maxv[-1])]
second = []

for i in maxv:
    for j in dicn[i - 1]:
        if len(dicn[i - 1][j]) % 2 == 1:
            # t = dicn[i-1][j].pop()
            first[i - 1].append(dicn[i - 1][j].pop())
        if len(dicn[i - 1][j]) > 0:
            second += dicn[i - 1][j]

t = []
c = 0

# print(first)
# print(second)

for f in first:
    while 2 <= len(f) and 2 <= len(second):
        c += 1
        t.extend(
            (
                " ".join([f.pop(), second.pop()]),
                " ".join([f.pop(), second.pop()]),
            )
        )
while len(second) >= 4:
    c += 1
    q = []
    w = []
    q.append(second.pop())
    w.append(second.pop())
    q.append(second.pop())
    w.append(second.pop())
    t.extend((" ".join(q), " ".join(w)))
print(len(t) // 2)
for i in t:
    print(i)
