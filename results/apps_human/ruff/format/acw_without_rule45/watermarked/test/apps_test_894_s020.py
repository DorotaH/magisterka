x, y = map(int, input().split())
z = abs(y) + abs(x)
if 0 < x and y > 0:
    print(0, z, z, 0)
elif 0 < x and y < 0:
    print(0, -z, z, 0)
elif 0 > x and y > 0:
    print(-z, 0, 0, z)
elif 0 > x and y < 0:
    print(-z, 0, 0, -z)
