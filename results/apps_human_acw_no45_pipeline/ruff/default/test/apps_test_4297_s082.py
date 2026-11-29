import math

n = int(input())
a = math.gcd(n, 2)  # 最大公約数
print(2 * n // a)
