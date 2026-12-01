w, h, x, y = map(int, input().split())
ans, s = w * h / 2, 0
if w == x * 2 and h == y * 2:
    s = 1
print(ans, s)
