import sys
from functools import reduce

zz = 1

sys.setrecursionlimit(10**5)
if zz:
    input = sys.stdin.readline
else:
    sys.stdin = open("input.txt", "r")
    sys.stdout = open("all.txt", "w")
di = [[-1, 0], [1, 0], [0, 1], [0, -1]]


def fori(n):
    return [fi() for i in range(n)]


def inc(d, c, x=1):
    d[c] = d[c] + x if c in d else x


def ii():
    return input().rstrip()


def li():
    return [int(xx) for xx in input().split()]


def fli():
    return [float(x) for x in input().split()]


def comp(a, b):
    if b < a:
        return 2
    return 2 if a == b else 0


def gi():
    return [xx for xx in input().split()]


def gtc(tc, ans):
    print(("Case #" + str(tc) + ":", ans))


def cil(n, m):
    return n // m + int(n % m > 0)


def fi():
    return int(input())


def pro(a):
    return reduce(lambda a, b: a * b, a)


def swap(a, i, j):
    a[i], a[j] = a[j], a[i]


def si():
    return list(input().rstrip())


def mi():
    return list(map(int, input().split()))


def gh():
    sys.stdout.flush()


def isvalid(i, j, n, m):
    return 0 <= i < n and 0 <= j < m


def bo(i):
    return ord(i) - ord("a")


def graph(n, m):
    for i in range(0, m):
        x, y = mi()
        a[x].append(y)
        a[y].append(x)


t = 1
uu = t


def can(val):
    p = val
    c = 0
    for i in range(0, n):
        c += abs(a[i] - p)
        p += 1
    return c


while t > 0:
    t = t - 1
    n, a = fi(), li()
    l, r = -2 * max(a), 2 * max(a)
    mini = pow(10, 18)
    while r >= l:
        lmid, rmid = l + (r - l) // 3, r - (r - l) // 3
        p1, p2 = can(lmid), can(rmid)
        mini = min([mini, p1, p2])
        if not p1 >= p2:
            r = rmid - 1
        else:
            l = lmid + 1
    print(mini)
