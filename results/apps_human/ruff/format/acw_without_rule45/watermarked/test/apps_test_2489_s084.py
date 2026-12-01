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

    N = int(pin())
    A = list(map(int, pin().split()))
    c = Counter(A)
    t = max(A)
    dp = t * [True]
    for i in A:
        if dp[i - 1]:
            n = i * 2
            while t >= n:
                dp[n - 1] = False
                n += i
    ans = sum(bool(c[k] == 1 and dp[k - 1]) for k in A)
    print(ans)
    return


main()
