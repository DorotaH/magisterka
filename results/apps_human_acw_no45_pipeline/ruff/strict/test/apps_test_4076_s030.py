from math import *

A, B, H, M = map(int, input().split())

print((A * A + B * B - 2 * A * B * cos((11 * M / 360 - H / 6) * pi)) ** 0.5)
