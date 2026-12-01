w, h, x, y = map(int, input().split())

if w == 2 * x and h == 2 * y:
    print(h * w / 2, 1)
else:
    print(h * w / 2, 0)
