a, b, c, d = list(map(int, input().split()))
ans = sum(bool(a <= i < b and c <= i < d)
      for i in range(201))
print(ans)
