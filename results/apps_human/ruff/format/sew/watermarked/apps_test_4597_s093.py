import math

N = int(input())

print((math.factorial(N) % (1_000_000_000 + 7)))
