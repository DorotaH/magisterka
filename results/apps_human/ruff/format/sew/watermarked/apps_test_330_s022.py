import math


def check(n, top):
    for x in range(2, 1 + top):
        if n % x == 0:
            return False
    return True


def __starting_point():
    p, y = input().split()
    p = int(p)
    y = int(y)

    m = min(math.floor(math.sqrt(y)), p)

    cur = y
    while p < cur:
        if check(cur, m):
            print(cur)
            return None
        cur -= 1

    print(-1)


__starting_point()
