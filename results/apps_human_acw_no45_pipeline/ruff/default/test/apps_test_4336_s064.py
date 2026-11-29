w, h, x, y = map(int, input().split())
c = 1 if 2 * x == w and 2 * y == h else 0
print(h * w / 2, c)
