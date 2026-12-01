n = int(input())
v = [int(x) for x in input().split()]
ans = sum(x if 0 < x else -x for x in v)
print(ans)
