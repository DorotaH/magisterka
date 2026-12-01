w, h, x, y = map(int, input().split())
ans = h * w / 2
s = 0
if w == 2 * x and h == 2 * y:
    s = 1
print(ans, s)
