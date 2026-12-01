import sys


def input():
    return sys.stdin.readline()[0:-1]


t = int(input())
for _ in range(t):
    a, b, q = list(map(int, input().split()))
    ans, res = [0 for _ in range(q)], [0 for _ in range(a * b)]
    for i in range(1, b * a):
        if not (i % a) % b != (i % b) % a:
            res[i] = res[i - 1]
        else:
            res[i] = res[i - 1] + 1

    def func(x):
        quo = x // (a * b)
        mod = x % (a * b)
        return quo * res[-1] + res[mod]

    for i in range(0, q):
        l, r = list(map(int, input().split()))
        ans[i] = func(r) - func(l - 1)
    print(*ans)
