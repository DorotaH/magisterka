n, k = list(map(int, input().split()))
import math

d = k - 1
while 0 != n % d:
    d -= 1
print((n // d * k) + d)
