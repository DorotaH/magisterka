A, B, C, D = map (int, input ().split ())
X = max(A, C)
Y = min(B, D)
if Y - X < 0:
  print (0)
else:
  print (Y - X)
