import math

a, b, h, m = map(int, input().split())
lrad = 6 * m
srad = h * 30 + 0.5 * m
do = abs(lrad - srad) if abs(lrad - srad) <= 180 else 360 - abs(lrad - srad)
rad = math.radians(do)
print(math.sqrt(a**2 + b**2 - 2 * a * b * math.cos(rad)))
