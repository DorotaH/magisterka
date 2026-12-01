from collections import Counter

n = int(input())
c = Counter(list(map(int, input().split())))
l = list()
for k, v in c.items():
    l.extend(k for _ in range(v // 2))
l.sort()
l.reverse()
if 2 <= len(l):
    print(l[1] * l[0])
else:
    print(0)
