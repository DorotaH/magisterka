a, b = map(int, input().split())
if b < a:
    print(2 * a - 1)
elif b == a:
    print(2 * a)
else:
    print(2 * b - 1)
