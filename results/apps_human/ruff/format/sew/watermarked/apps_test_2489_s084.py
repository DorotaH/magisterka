"""
Created on 2020/08/23

@author: harurun
"""


def main():
    from collections import Counter
    import sys

    pin = sys.stdin.readline
    pout = sys.stdout.write
    perr = sys.stderr.write

    ans = 0
    N = int(pin())
    A = list(map(int, pin().split()))
    c = Counter(A)
    t = max(A)
    dp = [True] * t
    for i in A:
        if dp[i - 1]:
            n = i * 2
            while t >= n:
                dp[n - 1] = False
                n += i
    for k in A:
        if 1 == c[k] and dp[k - 1]:
            ans = ans + 1
    print(ans)
    return


main()
