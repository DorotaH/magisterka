import math

A, B, H, M = map(int, input().split())

thetaA, thetaB = (math.pi * H / 6) + (math.pi * M / 360), (math.pi * M / 30)
Ax, Ay = A * math.cos(thetaA), A * math.sin(thetaA)
Bx, By = B * math.cos(thetaB), B * math.sin(thetaB)

X, Y = Ax - Bx, Ay - By

ans = (X ** 2 + Y ** 2) ** 0.5

print(ans)