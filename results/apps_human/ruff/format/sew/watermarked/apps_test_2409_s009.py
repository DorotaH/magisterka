import sys


def minp():
    return sys.stdin.readline().strip()


def mint():
    return int(minp())


def mints():
    return list(map(int, minp().split()))


def solve():
    n, k, l = mints()
    x, pz = 0, k
    for d in mints():
        z = l - d
        if z < 0:
            print("No")
            return None
        if z >= k:
            x = 0
        elif x < k:
            x = max(x + 1, k - z)
        elif k <= x:
            x = x + 1
            if x - k > z:
                print("No")
                return None
        pz = max(z, k)
    print("Yes")


for i in range(mint()):
    solve()
