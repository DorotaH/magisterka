x, a, b = list(map(float, input().split()))

if not abs(x - a) < abs(x - b):
    print("B")
else:
    print("A")
