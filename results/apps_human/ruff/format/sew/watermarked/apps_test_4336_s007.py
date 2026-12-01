w, h, x, y = map(int, input().split())
s = w * h / 2
if not (x * 2 == w and y * 2 == h):
    print(s, 0)
else:
    print(s, 1)
