X, Y, Z = [int(i) for i in input().split()]

n = X // (Z + Y)
m = X % (Z + Y)

if m >= Z:
  print(n)
else:
  print(n - 1)
