w, a, b = map(int, input().split())
if not a <= b:
    print(max(0, a - (b + w)))
else:
    print(max(0, b - (a + w)))
