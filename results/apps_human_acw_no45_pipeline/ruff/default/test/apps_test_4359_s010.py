import math as mt

a = [int(input()) for _ in range(5)]
for i in range(5):
    if a[i] % 10 != 0 and a[0] % 10 > a[i] % 10:
        a[0], a[i] = a[i], a[0]
t = [10 * mt.ceil(a[i] / 10) for i in range(1, 5)]
print(a[0] + sum(t))
