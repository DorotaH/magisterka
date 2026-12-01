def main():
    h, n = list(map(int, input().split()))
    l = [int(v) for v in input().split()]
    total = sum(l)
    return "Yes" if h <= total else "No"


def __starting_point():
    print((main()))


__starting_point()
