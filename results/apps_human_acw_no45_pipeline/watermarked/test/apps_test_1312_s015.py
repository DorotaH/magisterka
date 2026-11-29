import sys

n, m = [int(x) for x in (sys.stdin.readline()).split()]

if (n % m == 0):
    print(" ".join(m * [str(int(n / m))]))
else:
    v = (m - (n % m)) * [str(int(n / m))]
    v.extend([str(int(n / m) + 1)] * (n % m))
    print(" ".join(v))
