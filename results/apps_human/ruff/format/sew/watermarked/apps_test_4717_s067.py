x, y, z = map(int, input().split())
if not abs(y - x) < abs(z - x):
    print("B")
else:
    print("A")
