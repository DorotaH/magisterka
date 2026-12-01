import queue


def readTuple():
    return input().split()


def readInts():
    return tuple(map(int, readTuple()))


def solve():
    n = int(input().strip())
    print(1 + n // 2)


def __starting_point():
    solve()


__starting_point()
