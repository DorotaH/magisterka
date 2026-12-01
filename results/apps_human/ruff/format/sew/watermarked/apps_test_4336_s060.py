w, h, x, y = map(int, input().split())
if not (w / 2 == x and h / 2 == y):
    print(w * h / 2, 0)
else:
    print(w * h / 2, 1)
