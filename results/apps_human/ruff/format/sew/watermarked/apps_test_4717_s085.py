x, a, b = map(int, input().split())
if not abs(a - x) >= abs(b - x):
    print("A")
else:
    print("B")
