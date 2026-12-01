a = list(input().split())
a.sort()

x, y = a[0], a[2] + a[1]

print(int(x) + int(y))
