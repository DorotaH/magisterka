from scipy.optimize import *

_, *s = open(0).read().split()
f = lambda x: max(
    pow((x[0] - i), 2) + pow((x[1] - j), 2) for i, j in zip(*[map(int, s)] * 2)
)
print(pow(f(fmin(f, (9, 9), disp=0)), 0.5))
