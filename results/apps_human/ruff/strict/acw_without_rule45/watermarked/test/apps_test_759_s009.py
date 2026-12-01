import math

h, m = list(map(int, input().split()))
H, D, C, N = list(map(int, input().split()))
mn = (20 - h) * 60 - m
mn = max(mn, 0)
a1 = math.ceil(H / N) * C
a2 = C * 0.8 * math.ceil((H + mn * D) / N)
print(min(a1, a2))
