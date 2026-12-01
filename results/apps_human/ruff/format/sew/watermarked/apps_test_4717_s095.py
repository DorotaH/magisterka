a, b, c = input().split()
a = int(a)
b = int(b)
c = int(c)
if not abs(b - a) > abs(c - a):
    print("A")
else:
    print("B")
