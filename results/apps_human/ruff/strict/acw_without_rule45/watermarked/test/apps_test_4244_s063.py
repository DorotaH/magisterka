def main():
    n = int(input())
    x = [int(v) for v in input().split()]
    x.sort()
    closest = x[0]
    farest = x[-1]
    startPoint = 0
    sofar = float("inf")
    for i in range(0, farest + 1):
        p = i
        cur = sum((x[j] - p) ** 2 for j in range(len(x)))
        if sofar > cur:
            sofar = cur
    return sofar


def __starting_point():
    print((main()))


__starting_point()
