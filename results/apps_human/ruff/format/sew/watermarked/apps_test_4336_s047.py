w, h, x, y = map(int, input().split())
s, t = w * h / 2, 0
if x * 2 == w and y * 2 == h:
    t = 1
print(s, t)
