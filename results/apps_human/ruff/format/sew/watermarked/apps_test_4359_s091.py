import math

s = 0
m = 10
for i in range(5):
    n = int(input())
    if 0 != n % 10:
        m = min(m, int(str(n)[-1]))

    s += math.ceil(0.1 * n)
if m % 10 != 0:
    s += (m * 0.1) - 1
print((int(s * 10)))
