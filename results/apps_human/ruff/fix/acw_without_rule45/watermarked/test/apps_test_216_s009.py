n = int(input())
v = [int(x) for x in input().split()]
ans = sum(x if x > 0 else -x for x in v)
print(ans)
