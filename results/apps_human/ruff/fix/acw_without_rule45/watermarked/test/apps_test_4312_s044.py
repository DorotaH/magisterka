import math

a, b, c, d = map(int, input().split())

x = math.ceil(a / d)
z = math.ceil(c / b)


def result():
    return 'Yes' if z <= x else 'No'


print(result())
