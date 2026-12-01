W, a, b = map(int, input().split())

if not abs(b - a) - W <= 0:
    print(abs(b - a) - W)
else:
    print(0)
