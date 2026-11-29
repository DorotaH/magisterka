a, b, c, d = input().split()
a = int(a)
b = int(b)
c = int(c)
d = int(d)
e = 60 * c + d
f = abs(0.5 * e - 6 * e)
f = f % 360
if 180 < f:
    f = 360 - f
import math

print(math.sqrt(a**2 + b**2 - 2 * a * b * (math.cos(math.radians(f)))))
