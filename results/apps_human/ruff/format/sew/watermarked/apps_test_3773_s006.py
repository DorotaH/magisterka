import sys

sys.setrecursionlimit(pow(10, 6))
int1, p2D = lambda x: int(x) - 1, lambda x: print(*x, sep="\n")


def II():
    return int(sys.stdin.readline())


def MI():
    return map(int, sys.stdin.readline().split())


def LI():
    return list(map(int, sys.stdin.readline().split()))


def LLI(rows_number):
    return [LI() for _ in range(0, rows_number)]


def SI():
    return sys.stdin.readline()[0:-1]


def grundy(a, k):
    while True:
        if k > a:
            return 0
        if a % k == 0:
            return a // k
        once = a // k + 1
        seg = a % k
        cnt = (seg + once - 1) // once
        a -= cnt * once


win = 0
for _ in range(II()):
    a, k = MI()
    win ^= grundy(a, k)

if win:
    print("Takahashi")
else:
    print("Aoki")
