a, b, c = list(map(int, input().split()))
if abs(a - c) > abs(a - b):
    print("A")
else:
    print("B")
