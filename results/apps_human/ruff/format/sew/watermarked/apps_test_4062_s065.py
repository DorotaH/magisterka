# coding: utf-8
import math

num_list = list(map(int, input().split()))
a, b = num_list[0], num_list[1]
c, d = num_list[2], num_list[3]

result = max(max(c * a, d * a), max(c * b, d * b))

print(result)
