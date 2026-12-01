#!/usr/bin/env python3
import sys

sys.setrecursionlimit(1000000)
from collections import deque

# スペース区切りの整数の入力
N, K = list(map(int, input().split()))
# 配列の入力
data = list(map(int, input().split()))

data.sort()

ans = sum(data[i] for i in range(K))
print(ans)
