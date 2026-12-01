x, a, b = map(int, input().split())

A, B = abs(a - x), abs(b - x)

if not A < B:
    print("B")
else:
    print("A")
