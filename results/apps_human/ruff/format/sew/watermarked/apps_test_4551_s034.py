a, b, c, d = map(int, input().split())
e, f = a + b, c + d
if e < f:
    print("Right")
elif f == e:
    print("Balanced")
else:
    print("Left")
