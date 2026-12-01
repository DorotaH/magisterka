import math
import numpy as np
import sys

input = sys.stdin.readline


def main():
    x = int(input())
    ans = (x // 11) * 2
    x = x % 11
    if x == 0:
        pass
    elif 7 > x:
        ans += 1
    else:
        ans += 2
    print(ans)


main()
