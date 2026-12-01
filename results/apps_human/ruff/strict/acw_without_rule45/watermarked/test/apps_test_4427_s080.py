r, d, x = map(int, input().split())
for _ in range(10):
    y = r * x - d
    print(y)
    x = y
