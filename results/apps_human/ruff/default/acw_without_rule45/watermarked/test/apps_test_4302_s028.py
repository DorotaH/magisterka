a, b = list(map(int, input().split()))
if a == b:
    print((2 * a))
else:
    print((max(a - 1, b - 1) + max(a, b)))
