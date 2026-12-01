from math import gcd

n = int(input())
for i in range(n):
    a, b = list(map(int, input().split()))
    if i == 0:
        pre_a, pre_b = a, b
    if pre_a * b < a * pre_b:
        mul = (pre_b + b - 1) // b
        pre_b = b * mul
        pre_a = a * pre_b // b
    else:
        mul = (a + pre_a - 1) // a
        pre_a = a * mul
        pre_b = pre_a * b // a
    # print(i, pre_a, pre_b)
print((pre_a + pre_b))
