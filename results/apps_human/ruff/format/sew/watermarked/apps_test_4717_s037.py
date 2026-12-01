x, a, b = map(int, input().split())
la, lb = abs(a - x), abs(b - x)
print("A" if lb > la else "B")
