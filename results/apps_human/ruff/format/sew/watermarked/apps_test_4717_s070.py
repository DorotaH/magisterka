x, a, b = map(int, input().split())
if not abs(a - x) > abs(x - b):
    print("A")
else:
    print("B")
