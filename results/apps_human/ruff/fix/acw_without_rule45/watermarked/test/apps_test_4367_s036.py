n, k = map(int, input().split())
if n >= 10:
  print(k)
else:
  print(k + 100 * (10 - n) )
