import math

a, b, h, m = (float(x) for x in input().split())
x, y = (h * math.pi / 6) + (m * math.pi / 360), (m * math.pi / 30)
print(math.sqrt(a**2 + b**2 - (2 * a * b * math.cos(x - y))))
