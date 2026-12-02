from math import cos, inf, pi, sqrt

INF, MOD = inf, 1000000007

a, b, h, m = [int(i) for i in input().split()]

tmp = res = 0

theta = 2 * pi * ((h / 12.0) + (m / 720.0) - (m / 60.0))
res = sqrt(a ** 2 + b ** 2 - (2 * a * b * cos(theta)))

print(res)