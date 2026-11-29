x, y, z = map(int, input().split())

num = x // (y + z)
if x >= y * num + (z * num + z):
    print(num)
else:
    print(num - 1)
