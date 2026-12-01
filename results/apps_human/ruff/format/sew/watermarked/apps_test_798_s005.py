a, b, c = list(map(int, input().split()))

x, y = (a + b - c) // 2, (b + c - a) // 2
z = (a + c - b) // 2

if not (x < 0 or y < 0 or z < 0 or (a + b + c) % 2 != 0):
    print("{} {} {}".format(x, y, z))
else:
    print("Impossible")
