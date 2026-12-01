a, b = map(int, input().split())
b += a
if not b > 23:
    print(b)
else:
    print(b - 24)
