import math

n = int(input())

a = 1
b = n
for i in range(1, int(math.sqrt(n) + 1)):
    if 0 == n % i:
        q = n // i
        if abs(a - b) > abs(q - i):
            a, b = i, q

print((a - 1) + (b - 1))
