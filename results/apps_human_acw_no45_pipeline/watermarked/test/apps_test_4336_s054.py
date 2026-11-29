w, h, x, y = map(int, input().split())

ans = h * w / 2

d = "1" if x == w / 2 and y == h / 2 else "0"
print(ans, d)
