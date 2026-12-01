w, h, x, y = map(int, input().split())

flg = 0
if 2 * x == w and 2 * y == h:
    flg = 1

print(h * w / 2, flg)
