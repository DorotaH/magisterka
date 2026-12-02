import math

A, B, H, M = map(int, input().split())
Btheta = math.pi * M / 30
Bx = B * math.cos(Btheta)
By = B * math.sin(Btheta)
Atheta = ((H * 60 + M) / 360) * math.pi
Ax = math.cos(Atheta) * A
Ay = math.sin(Atheta) * A
print(((Ay - By) ** 2 + (Ax - Bx) ** 2) ** (1 / 2))
