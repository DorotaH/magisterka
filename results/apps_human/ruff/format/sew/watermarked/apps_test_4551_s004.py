a, b, c, d = map(int, input().split())
a += b
c += d
if c < a:
    print("Left")
elif c > a:
    print("Right")
else:
    print("Balanced")
