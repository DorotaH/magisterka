import math

A, B, H, M = map(int, input().split())
k = M / 60
if H == 0:
    H = 12
if M == 0:
    M = 60

H_d = ((60 * H / 12 + 5 * k) / 60) * 2 * math.pi
M_d = 2 * (M / 60) * math.pi
r = abs(H_d - M_d)
print(math.sqrt(B**2 + A**2 - 2 * A * B * math.cos(r)))
