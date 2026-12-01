a, b = map(int, input().split())
if not a >= 10:
    print(b + 100 * (10 - a))
else:
    print(b)
