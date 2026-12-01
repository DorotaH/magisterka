a, b = map(int, input().split())
if not a == b:
    print(max(2 * a - 1, 2 * b - 1))
else:
    print(a + b)
