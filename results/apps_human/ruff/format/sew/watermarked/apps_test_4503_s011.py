def main():
    h, n = list(map(int, input().split()))
    l = []
    for v in input().split():
        l.append(int(v))
    total = sum(l, 0)
    if total >= h:
        return "Yes"
    return "No"


def __starting_point():
    print((main()))


__starting_point()
