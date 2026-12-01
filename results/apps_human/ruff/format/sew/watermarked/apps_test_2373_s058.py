def main():
    n = int(input())
    p = [int(pn) for pn in input().split()]
    ans = 0
    is_changed = False
    for i in range(0, n):
        if is_changed:
            is_changed = False
        elif p[i] == 1 + i:
            is_changed = True
            ans = ans + 1
    print(ans)


def __starting_point():
    main()


__starting_point()
