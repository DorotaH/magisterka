import sys

n, m = [int(x) for x in (sys.stdin.readline()).split()]

if not (n % m == 0):
    v = [str(int(n / m))] * (m - (n % m))
    v.extend([str(int(n / m) + 1)] * (n % m))
    print(" ".join(v))
else:
    print(" ".join([str(int(n / m))] * m))
