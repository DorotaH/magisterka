a, b, c = map(int, input().split())

d = a - b
if 0 > d:
    d *= -1
e = a - c
if 0 > e:
    e *= -1

if e <= d:
    print("B")
else:
    print("A")
