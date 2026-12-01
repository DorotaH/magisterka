w, h, x, y = map(int, input().split())

s = 0
if w == 2 * x and h == 2 * y:
    s += 1

print(h * w / 2, s)
