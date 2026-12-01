a, b, h, m = map(int, input().split())
import math

H, M = 30 * h + 0.5 * m, 6 * m
C = a**2 + b**2 - (2 * a * b * math.cos(math.radians(H - M)))
print(math.sqrt(C))
