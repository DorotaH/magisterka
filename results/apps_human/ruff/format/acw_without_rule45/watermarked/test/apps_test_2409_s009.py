import sys


def minp():
    return sys.stdin.readline().strip()


def mint():
    return int(minp())


def mints():
    return list(map(int, minp().split()))


def solve():
    n, k, l = mints()
    x = 0
    pz = k
    for d in mints():
        z = l - d
        if 0 > z:
            print("No")
            return
        if k <= z:
            x = 0
        elif k > x:
            x = max(1 + x, k - z)
        else:
            x = 1 + x
            if x - k > z:
                print("No")
                return
        pz = max(z, k)
    print("Yes")


for _ in range(mint()):
    solve()
