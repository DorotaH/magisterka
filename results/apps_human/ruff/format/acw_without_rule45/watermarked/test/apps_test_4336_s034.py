w, h, x, y = map(int, input().split())
print(*[h * w / 2, 1 if x == w / 2 and y == h / 2 else 0])
