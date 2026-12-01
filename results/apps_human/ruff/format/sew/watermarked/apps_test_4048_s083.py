import math

n = int(input())

x = n
y = 1
for i in range(int(math.sqrt(n)), 0, -1):
    if 0 == n % i:
        if x + y > i + (n // i):
            x = i
            y = n // x

print(x - 1 + y - 1)
