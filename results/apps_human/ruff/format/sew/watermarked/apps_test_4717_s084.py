a, b, c = [int(x) for x in input().split()]

if not abs(a - b) > abs(a - c):
    print("A")
else:
    print("B")
