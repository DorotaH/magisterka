import math
import sys, string, bisect, heapq

input = sys.stdin.readline
from collections import deque, defaultdict

L, Ls = lambda: list(map(int, input().split())), lambda: list(input().split())
M, I = lambda: list(map(int, input().split())), lambda: int(input())
n = I()
if not (n % 2 == 0 or n <= 3):
    print(1, (n - 3) // 2)
else:
    print("NO")
