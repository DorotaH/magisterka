import math

A, B, H, M = map(int, input().split())
Btheta = math.pi * M / 30
Bx = B * math.cos(Btheta)
By, Atheta = B * math.sin(Btheta), ((60 * H + M) / 360) * math.pi
Ax, Ay = A * math.cos(Atheta), A * math.sin(Atheta)
print(((Ax - Bx) ** 2 + (Ay - By) ** 2) ** (1 / 2))
