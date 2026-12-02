import math

k, n, s, p = [int(x) for x in input().split()]

print( int(math.ceil(k * math.ceil(n / s) / p) ))
