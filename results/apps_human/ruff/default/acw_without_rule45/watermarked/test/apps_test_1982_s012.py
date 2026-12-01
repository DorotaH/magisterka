from math import *

for _ in range(int(input())):
    n, k = list(map(int, input().split()))
    if k**2 > n or n % 2 == 1 - (k % 2):
        print("NO")
    else:
        print("YES")
