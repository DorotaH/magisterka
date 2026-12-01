from itertools import combinations

n = int(input())
d = list(map(int, input().split()))
c = combinations(d, 2)
sumd = sum(y * x for x, y in c)
print(sumd)
