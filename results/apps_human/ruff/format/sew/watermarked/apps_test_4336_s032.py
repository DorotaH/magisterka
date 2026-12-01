w, h, x, y = map(int, input().split())

if not (2 * x == w and 2 * y == h):
    print(w * h / 2, 0)
else:
    print(w * h / 2, 1)
