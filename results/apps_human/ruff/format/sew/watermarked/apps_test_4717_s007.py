a = [int(x) for x in input().split()]
if not abs(a[1] - a[0]) > abs(a[2] - a[0]):
    print("A")
else:
    print("B")
