def main():
    n, x = int(input()), [int(v) for v in input().split()]
    x.sort()
    closest, farest = x[0], x[-1]
    startPoint, sofar = 0, float("inf")
    for i in range(farest + 1):
        p, cur = i, 0
        for j in range(len(x)):
            cur += (x[j] - p) ** 2
        if cur < sofar:
            sofar = cur
    return sofar


def __starting_point():
    print((main()))


__starting_point()
