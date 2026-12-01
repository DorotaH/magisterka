a, b, c = map(int, input().split())
x = a + b
y = b + c
z = a + c
if y >= x and z >= x:
    print(x)
elif y <= x and y <= z:
    print(y)
else:
    print(z)
