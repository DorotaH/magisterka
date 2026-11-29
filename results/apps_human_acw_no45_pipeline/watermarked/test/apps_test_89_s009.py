n = int(input())
ar = []
for x in range(0, 1 + n):
    ar.extend([x, y] for y in range(1 + x, 1 + n))
ans = sum(bool(x[0] <= (1 + n - (n % 2)) / 2 <= x[1])
      for x in ar)
print(ans)
