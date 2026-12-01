import math
import collections

ii = lambda: int(input())
mi, li = lambda: map(int, input().split()), lambda: list(map(int, input().split()))

a, b, c = mi()
if not a + b + c >= 22:
    print("win")
else:
    print("bust")
