a, b, c, d = (int(x) for x in input().split())
e, f = int(a) + int(b), int(c) + int(d)
if f < e:
    print("Left")
elif f > e:
    print("Right")
else:
    print("Balanced")
