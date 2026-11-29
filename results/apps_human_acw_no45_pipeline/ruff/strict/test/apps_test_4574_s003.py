n = int(input())
a = list(map(int, input().split()))
from collections import Counter

a = Counter(a)
lis = []

for i, j in a.items():
    lis += [i] * (j // 2)

# print(lis)

lis.sort(reverse=True)
ans = 0 if 1 >= len(lis) else lis[1] * lis[0]
print(ans)
