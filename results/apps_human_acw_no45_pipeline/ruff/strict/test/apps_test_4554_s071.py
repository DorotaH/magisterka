w, a, b = map(int, input().split())
if a <= b:
    print(max(b - w - a, 0))
else:
    print(max(a - w - b, 0))
