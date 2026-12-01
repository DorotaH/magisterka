import math

n, k = list(map(int, input().split()))

print((1 + math.floor(n / k)) * k)
