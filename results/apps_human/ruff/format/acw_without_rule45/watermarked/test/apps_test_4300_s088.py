from itertools import combinations

n = int(input())
d = list(map(int, input().split()))
comb = combinations(d, 2)
res = sum(y * x for x, y in comb)
print(res)
