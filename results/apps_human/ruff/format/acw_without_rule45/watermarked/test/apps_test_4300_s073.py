import itertools

n = int(input())
d = list(map(int, input().split()))
M = [list(v) for v in itertools.combinations(d, 2)]
ans = sum(m[0] * m[1] for m in M)
print(ans)
