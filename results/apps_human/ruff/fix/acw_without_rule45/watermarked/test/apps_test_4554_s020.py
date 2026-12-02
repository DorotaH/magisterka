w, a, b = map(int, input().split())
if (a < b and a + w > b) or (a >= b and a > b and w + b > a) or (a >= b and a <= b):
  print(0)
elif a < b:
  print(b - a - w)
else:
  print(a - b - w)
