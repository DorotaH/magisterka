import numpy, scipy.optimize as s

i, j = numpy.loadtxt(open(0), skiprows=1).T
f = lambda x: max(pow((x[0] - i), 2) + pow((x[1] - j), 2))
print(pow(f(s.fmin(f, (9, 9), disp=0)), 0.5))
