N = int(input())
D = list(map(int, input().split()))
from itertools import combinations

ans = sum(i * j for i, j in combinations(D, 2))
print(ans)
