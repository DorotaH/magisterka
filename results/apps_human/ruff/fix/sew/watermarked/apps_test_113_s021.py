from math import gcd

n, k = list(map(int , input().split()))
l, g = n * (10 ** k), gcd(n, 10 ** k)
print(l // g)