import math

n, k = list(map(int, input().split()))
total, none = n, math.ceil(n / 2)
n -= none
index = n // (1 + k)
a, b = index, index * k
none += n - (a + b)
print(a, b, none)
