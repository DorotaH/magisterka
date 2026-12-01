a, b, c = input().split()
a = int(a)
b = int(b)
c = int(c)
if b <= c and a + b >= c or b > c and a + c >= b:
    print(0)
elif b <= c:
    print(c - b - a)
else:
    print(b - c - a)
