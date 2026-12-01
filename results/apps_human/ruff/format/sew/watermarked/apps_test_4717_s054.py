x, a, b = map(int, input().split())
if not abs(x - b) > abs(x - a):
    print("B")
else:
    print("A")
