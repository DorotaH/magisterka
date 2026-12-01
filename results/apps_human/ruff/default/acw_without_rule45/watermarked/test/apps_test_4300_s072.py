from itertools import combinations

n = int(input())
d = list(map(int, input().split()))
d = combinations(d, 2)
ans = sum(i * j for i, j in d)
print(ans)
