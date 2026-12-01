def main():
    n, cur = list(map(int, input().split()))
    frustr = 0
    for i in range(0, n):
        c, amo = input().split()
        amo = int(amo)
        if not c == "+":
            if cur >= amo:
                cur -= amo
            else:
                frustr += 1
        else:
            cur += amo
    print(cur, frustr)


def __starting_point():
    main()


__starting_point()
