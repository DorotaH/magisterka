from scipy import optimize
import numpy as np

n = int(input())
points = []
for i in range(n):
    points.append(tuple(map(int, input().split())))

maxd = 0


def d(xy):
    maxd = 0
    x, y = xy
    for p in points:
        px, py = p
        d = np.linalg.norm((x - px, y - py))
        if d > maxd:
            maxd = d
    return maxd


opt = optimize.fmin(d, np.zeros(2), ftol=10 ** (-6), disp=0)
print(d(opt))
