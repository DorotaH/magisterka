(a, b, c) = (int(s) for s in input().split())
x = (a + b - c) // 2
y = b - x
z = c - y
if 2 * x == a + b - c and 0 <= x and y >= 0 and 0 <= z:
    print(x, y, z)
else:
    print("Impossible")
