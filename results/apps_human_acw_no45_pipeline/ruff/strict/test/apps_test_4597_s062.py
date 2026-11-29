import math

N = int(input())

p = 1
for i in range(2, N + 1):
    p *= i
    p = p % (7 + 1000000000)

print(p)
