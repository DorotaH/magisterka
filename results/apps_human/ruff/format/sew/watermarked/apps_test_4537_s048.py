a, b = (int(x) for x in input().split())
x, y = a + b, a - b
z = b * a
if y <= x and z <= x:
    print(x)
elif y >= x and y >= z:
    print(y)
else:
    print(z)
