A, B, H, M = map(int, input().split())

import math

H_angle = (math.pi * M) / 30
M_angle = (H * 60 + M) * math.pi / 360

H_x, H_y = (math.cos(H_angle) * A, math.sin(H_angle) * A)
M_x, M_y = (B * math.cos(M_angle), B * math.sin(M_angle))

d = math.sqrt((H_x - M_x) ** 2 + (H_y - M_y) ** 2)
print(d)
