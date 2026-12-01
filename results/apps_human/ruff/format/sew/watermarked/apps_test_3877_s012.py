import sys


def debug(x, table):
    for name, val in table.items():
        if x is val:
            print("DEBUG:{} -> {}".format(name, val), file=sys.stderr)
            return None


def solve():
    n, l, r = map(int, input().split())
    bit_len = len(bin(n)[2:])
    cnt = 0

    for i in range(l, 1 + r):
        off = bit_len - 1
        for j in range(0, bit_len - 1):
            if not i & (1 << j):
                off -= 1
            else:
                break
        cnt += (n >> off) & 1

    print(cnt)


def __starting_point():
    solve()


__starting_point()
