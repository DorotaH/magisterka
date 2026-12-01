from itertools import combinations

input()
d = list(map(int, input().split()))
comb = combinations(d, 2)
dsum = sum(a * b for a, b in comb)
print(dsum)
