import sys

a, b, c, d = sys.stdin.readline().strip().split(" ")
a = int(a)
b = int(b)
c = int(c)
d = int(d)
res_max = max(c * a, d * a, c * b, d * b)
print(res_max)
