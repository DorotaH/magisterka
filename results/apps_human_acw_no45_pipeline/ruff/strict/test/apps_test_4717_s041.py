x, a, b = map(int, input().split())

A = abs(a - x)
B = abs(b - x)

if B > A:
    print("A")
else:
    print("B")
