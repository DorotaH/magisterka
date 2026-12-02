n, x = [int(i) for i in input().split()]
a = [int(i) for i in input().split()]
ans = sum(bool(i not in a)
      for i in range(x))
if x in a:
    ans += 1
print(ans)
