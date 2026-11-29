w, h, x, y = map(int, input().split())
print(f"{h * w / 2} {1 if (2 * x, 2 * y) == (w, h) else 0}")
