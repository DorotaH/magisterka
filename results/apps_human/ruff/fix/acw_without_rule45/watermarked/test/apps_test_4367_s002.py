n, x = list(map(int, input().split()))
if n >= 10:
  print(x)
else:
  y = x + 100 * (10 - n)
  print(y)

