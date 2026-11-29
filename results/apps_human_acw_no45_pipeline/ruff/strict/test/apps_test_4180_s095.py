import math

n = int(input())
num = int(math.ceil(float(n) / 1000))
print((1000 * num - n))
