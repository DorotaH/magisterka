import math

a, b, h, m = list(map(int, input().split()))

arg = min(abs(h * 30 - m * 5.5), 360 - abs(h * 30 - m * 5.5))

print((math.sqrt(a**2 + b**2 - 2 * a * b * math.cos(math.radians(arg)))))
