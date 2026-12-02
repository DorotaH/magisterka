n, r = list(map(int, input().split()))
if (n <= 10):
  print(r - (n - 10) * 100)
else:
  print(r)
