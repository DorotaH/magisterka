w, a, b = map(int, input().split())
print(max(0, b - a - w) if a <= b else max(0, a - b - w))
