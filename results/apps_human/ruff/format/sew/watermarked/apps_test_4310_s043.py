a = list(map(int, input().split()))
x, y = abs(a[0] - a[1]), abs(a[1] - a[2])
z = abs(a[2] - a[0])
m = max(x, y, z)
if m == x:
    print(y + z)
elif y == m:
    print(x + z)
else:
    print(x + y)
