x, y = list(map(int, input().split()))
print(max(y + x, x - y, y * x))
