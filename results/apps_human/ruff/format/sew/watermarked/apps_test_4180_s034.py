import math

N = int(input())
X = math.ceil(N / 1_000)
print((X * 1000) - N)
