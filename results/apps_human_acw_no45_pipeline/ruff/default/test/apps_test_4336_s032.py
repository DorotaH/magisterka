w, h, x, y = map(int, input().split())

if 2 * x == w and 2 * y == h:
    print(h * w / 2, 1)
else:
    print(h * w / 2, 0)
