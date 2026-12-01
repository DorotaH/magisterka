n, m = map(int, input().split())
al = []
for _ in range(n):
    ka = list(map(str, input().split()))
    for j in range(int(ka[0])):
        al.append(ka[1 + j])
from collections import Counter

l = Counter(al)
kazu = [l[str(i + 1)] for i in range(m)]
print(kazu.count(n))
