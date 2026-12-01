import math

n = int(input())

p10 = int(math.log10(1 + n))
p = pow(10, p10)
years = (int(n / p) + 1) * p - n

print(years)
