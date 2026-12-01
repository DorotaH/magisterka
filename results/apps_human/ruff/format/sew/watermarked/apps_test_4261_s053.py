a, b, c = map(int, input().split())
if not a - b - c >= 0:
    print(b + c - a)
else:
    print(0)
