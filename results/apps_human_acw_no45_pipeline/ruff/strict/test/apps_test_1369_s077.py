from scipy.optimize import *

_, *s = open(0).read().split()
f = lambda x: max((x[0] - i) ** 2 + (x[1] - j) ** 2 for i, j in zip(*2 * [map(int, s)]))
print(f(fmin(f, (9, 9), disp=0)) ** 0.5)
