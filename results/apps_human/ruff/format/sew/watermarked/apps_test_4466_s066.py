x, y, z = map(int, input().split())

num = x // (y + z)
if not x >= num * y + (num * z + z):
    print(num - 1)
else:
    print(num)
