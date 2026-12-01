import math

A, B, H, M = map(int, input().split())
sitaH, sitaM = (H * 60 + M) / 720 * 2 * math.pi, M / 60 * 2 * math.pi

posXH, posYH = A * math.cos(sitaH), A * math.sin(sitaH)
posXM, posYM = B * math.cos(sitaM), B * math.sin(sitaM)

delX, delY = posXH - posXM, posYH - posYM

d = (delX * delX + delY * delY) ** (1 / 2)
print(d)
