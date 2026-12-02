a, b = (int (x) for x in input ().split ())
x = a + b
y = a - b
z = a * b
if y <= x and z <= x:
  print (x)
elif y >= x and y >= z:
  print (y)
else:
  print (z)
