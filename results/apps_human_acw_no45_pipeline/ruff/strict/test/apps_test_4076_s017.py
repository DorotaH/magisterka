#!/usr/bin/env python3

# import
import math

# import numpy as np
A, B, H, M = list(map(int, input().split()))

h = 30 * H + M / 2
m = 6 * M
t = max(m, h) - min(m, h)
theta = min(t, 360 - t)
c = B**2 + A**2 - 2 * A * B * math.cos(theta / 180 * math.pi)
print((math.sqrt(c)))
