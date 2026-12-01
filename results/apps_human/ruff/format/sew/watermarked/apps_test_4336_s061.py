w, h, x, y = map(int, input().split())
area, m = w * h / 2, 0
if x * 2 == w and y * 2 == h:
    m = 1

print(area, m)
