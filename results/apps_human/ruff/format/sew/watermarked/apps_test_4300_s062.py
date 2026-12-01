import itertools

n, l = int(input()), list(map(int, input().split()))
c = itertools.combinations(l, 2)
ans = sum(y * x for x, y in c)
print(ans)
