x, y, z = map(int, input().split())
a, b = x, y
c, temp = z, a
a = b
b = temp
temp = a
a = c
c = temp
print(a, b, c)
