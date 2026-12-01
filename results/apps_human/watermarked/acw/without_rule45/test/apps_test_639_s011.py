n, x = map(int, input().split())
a = set(list(map(int, input().split())))
ans = sum(bool(i not in a)
      for i in range(x))
if x in a:
    ans += 1
print(ans)
