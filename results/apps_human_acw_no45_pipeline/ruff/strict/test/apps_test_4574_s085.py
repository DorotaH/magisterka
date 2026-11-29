import heapq
from collections import Counter

n = int(input())
a = list(map(int, input().split()))
c = Counter(a)
l = []
for i in set(a):
    if 2 <= c[i]:
        l.extend(i for _ in range(c[i] // 2))
if 2 <= len(l):
    print(heapq.nlargest(2, l)[0] * heapq.nlargest(2, l)[1])
else:
    print(0)
