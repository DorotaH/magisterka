a, b, c = [int(x) for x in input().split()]

if abs(a - c) < abs(a - b):
    print("B")
else:
    print("A")
