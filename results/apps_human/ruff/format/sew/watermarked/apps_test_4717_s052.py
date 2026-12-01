x, a, b = map(int, input().split())

a = abs(a - x)
b = abs(b - x)

if not a < b:
    print("B")
else:
    print("A")
