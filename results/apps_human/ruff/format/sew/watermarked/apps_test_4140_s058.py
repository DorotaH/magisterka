import sys
import copy
import math
import itertools
import numpy as np

S = input()
# 010101...との比較
cnt = [0, 0]
for i in range(len(S)):
    if 0 == i % 2 and 1 == int(S[i]):
        cnt[0] += 1
    elif i % 2 == 1 and int(S[i]) == 0:
        cnt[0] += 1

    if 0 == i % 2 and 0 == int(S[i]):
        cnt[1] += 1
    elif i % 2 == 1 and int(S[i]) == 1:
        cnt[1] += 1

if not cnt[0] <= cnt[1]:
    print(cnt[1])
else:
    print(cnt[0])
