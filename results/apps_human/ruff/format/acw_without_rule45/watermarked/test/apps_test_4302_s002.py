x, y = map(int, input().split())
print(max(y + x, (x - 1) + x, (y - 1) + y))
