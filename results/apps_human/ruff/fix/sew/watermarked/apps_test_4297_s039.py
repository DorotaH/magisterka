import math


def  lcm(x, y):
    return  (y * x) // math.gcd(x, y)


n = int(input())
print(lcm(2, n))