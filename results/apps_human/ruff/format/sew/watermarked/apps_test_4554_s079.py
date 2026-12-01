w, a, b = list(map(int, input().split()))
if not a < b:
    print((a - b - w if a - b - w > 0 else 0))
else:
    print((b - a - w if b - a - w > 0 else 0))
