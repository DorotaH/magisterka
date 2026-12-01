a, b, c = map(int, input().split())
x, y = a + b, b + c
z = c + a
if x <= y and x <= z:
    print(x)
elif x >= y and z >= y:
    print(y)
else:
    print(z)
