import sys
from collections import Counter

read = sys.stdin.read
readline = sys.stdin.readline
readlines = sys.stdin.readlines
sys.setrecursionlimit(10 ** 9)
INF = 1 << 60
MOD = 1000000007


def main():
    N, *A = list(map(int, read().split()))

    ans = 0
    counter = Counter(A)
    vec1 = [k for k, v in list(counter.items()) if 2 <= v]
    vec2 = [k for k, v in list(counter.items()) if v >= 4]

    vec1.sort()
    if 2 <= len(vec1):
        ans = vec1[-1] * vec1[-2]

    vec2.sort()
    if vec2:
        ans = max(ans, vec2[-1] ** 2)

    print(ans)
    return


def __starting_point():
    main()


__starting_point()
