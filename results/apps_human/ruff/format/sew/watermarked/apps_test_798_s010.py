a, b, c = map(int, input().split())
x, y = ((a + b) - c) // 2, ((b + c) - a) // 2
z = ((a + c) - b) // 2
if (x + z) == a and (x + y) == b and (y + z) == c and -1 < x and -1 < y and -1 < z:
    print(x, y, z, sep=" ")
else:
    print("Impossible")
