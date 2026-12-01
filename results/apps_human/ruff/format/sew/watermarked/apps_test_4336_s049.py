w, h, x, y = map(int, input().split())
print(f"{w * h / 2} {1 if 2 * x == w and 2 * y == h else 0}")
