n, _ = map(int, input().split())
ans = n - sum(map(int, input().split()), 0)
if ans < 0:
    ans = -1
print(ans)
