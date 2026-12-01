a, b, c = input().split()
a = int(a)
b = int(b)
c = int(c)
if not b <= c:
    if a + c >= b:
        print(0)
    else:
        print(b - c - a)
else:
    if a + b >= c:
        print(0)
    else:
        print(c - b - a)
