import sys

input = sys.stdin.readline
# fin = open('input.txt', 'r')
# input = fin.readline


def solve():
    u, v = list(map(int, input().split()))

    if u == 0:
        if 0 == v:
            print(0)
            return None
        if 1 == v % 2:
            print(-1)
            return None
        print(2)
        print(v // 2, v // 2)
        return

    if v < u:
        print(-1)
        return

    if u == v:
        print(1)
        print(u)
        return

    if u < v:
        if 1 == (v - u) % 2:
            print(-1)
            return None
        vu = (v - u) // 2
        if vu + u == u ^ vu:
            print(2)
            print(u + vu, vu)
            return None
        print(3)
        print(u, vu, vu)
        return


solve()
