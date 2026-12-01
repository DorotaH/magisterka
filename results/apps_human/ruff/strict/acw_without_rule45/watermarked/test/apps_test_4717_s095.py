a, b, c = input().split()
a = int(a)
b = int(b)
c = int(c)
if abs(c - a) < abs(b - a):
    print("B")
else:
    print("A")
