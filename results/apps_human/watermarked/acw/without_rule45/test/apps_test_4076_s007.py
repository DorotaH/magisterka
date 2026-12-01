import math

a, b, h, m = list(map(int, input().split()))

h_deg = (h * 60 + m) * (360 / (12 * 60))
m_deg = (360 / 60) * m
deg = abs(h_deg - m_deg)
rad = math.radians(deg)

c = a ** 2 + b ** 2 - 2 * a * b  * math.cos(rad)

print((math.sqrt(c)))

