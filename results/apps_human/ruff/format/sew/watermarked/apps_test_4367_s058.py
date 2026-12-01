def main():
    n, r = list(map(int, input().split()))
    if not n >= 10:
        return r + (100 * (10 - n))
    else:
        return r


def __starting_point():
    print((main()))


__starting_point()
