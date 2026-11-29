w, h, x, y = map(int, input().split())

ans = '1' if x == w / 2 and y == h / 2 else '0'
print(h * w / 2, ans)
