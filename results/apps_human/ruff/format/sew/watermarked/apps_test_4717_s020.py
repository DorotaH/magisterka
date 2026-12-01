x, a, b = list(map(int, input().split()))

if not abs(x - a) >= abs(x - b):
    print("A")
else:
    print("B")
