import sys
import copy
import math
import itertools
import numpy as np

l = [int(input()) for _ in range(5)]
# 10で割った余りが1以上で最も小さいものを探す
tmp = 0
cnt = 5
for i in range(5):
    if tmp < 10 - l[i] % 10 and l[i] % 10 != 0:
        tmp = 10 - l[i] % 10
        cnt = i
res = sum(
    l[i] if cnt != i and l[i] % 10 == 0 or cnt == i else 10 + l[i] - l[i] % 10
    for i in range(5)
)
print(res)
