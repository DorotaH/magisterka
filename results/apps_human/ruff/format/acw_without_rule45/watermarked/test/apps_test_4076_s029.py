import math

A, B, H, M = map(int, input().split())
sitaH = (H * 60 + M) / 720 * 2 * math.pi
sitaM = 2 * M / 60 * math.pi

posXH = math.cos(sitaH) * A
posYH = A * math.sin(sitaH)
posXM = math.cos(sitaM) * B
posYM = B * math.sin(sitaM)

delX = posXH - posXM
delY = posYH - posYM

d = (delX * delX + delY * delY) ** (1 / 2)
print(d)
