def main():
    input()
    l = [0, 0]
    a = "*"
    for b in input():
        l[b == a] += 1
        a = b
    print(l[0] + min(l[1], 2))


def __starting_point():
    main()


__starting_point()
