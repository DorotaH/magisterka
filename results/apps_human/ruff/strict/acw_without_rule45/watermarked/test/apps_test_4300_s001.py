import itertools

n = int(input())
Tako = list(map(int, input().split()))
ans = sum(y * x for x, y in itertools.combinations(Tako, 2))
print(ans)
