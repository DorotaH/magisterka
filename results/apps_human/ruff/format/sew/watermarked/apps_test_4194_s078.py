def calc(n, m):
    holidays, a = n, list(int(v) for v in input().split())
    ans = holidays - sum(a, 0)
    return ans if ans >= 0 else -1


def main():
    n, m = list(map(int, input().split()))
    return calc(n, m)


def __starting_point():
    print((main()))


__starting_point()
