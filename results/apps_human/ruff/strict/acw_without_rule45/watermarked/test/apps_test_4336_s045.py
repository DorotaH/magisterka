w, h, x, y = map(int, input().split())
if (x, y) == (w / 2, h / 2):
    print(h * w / 2, 1)
else:
    print(h * w / 2, 0)
