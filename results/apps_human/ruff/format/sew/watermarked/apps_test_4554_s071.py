w, a, b = map(int, input().split())
if not a <= b:
    print(a - w - b if a - w - b > 0 else 0)
else:
    print(b - w - a if b - w - a > 0 else 0)
