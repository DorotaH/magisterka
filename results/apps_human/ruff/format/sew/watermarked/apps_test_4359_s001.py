import math

a = list()
for i in range(0, 5):
    a.append(int(input()))
sum = 0
r = 10
for i in range(0, 5):
    if 0 == a[i] % 10:
        sum += a[i]
    elif a[i] % 10 != 0:
        r = min(r, a[i] % 10)
        sum += math.ceil(a[i] / 10) * 10
print(sum - 10 + r)
