from math import gcd

n = int(input())
for i in range(n):
    a, b = list(map(int, input().split()))
    if  0 == i:
        pre_a = a
        pre_b = b
    if not pre_a * b < pre_b * a:
        mul = (pre_a + a - 1) // a
        pre_a = mul * a
        pre_b = pre_a * b // a
    else:
        mul = (pre_b + b - 1) // b
        pre_b = mul * b
        pre_a = pre_b * a // b
    # print(i, pre_a, pre_b)
print((pre_a + pre_b))