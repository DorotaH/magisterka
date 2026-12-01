def main():
    n, a, x, b, y = map(int, input().strip().split())
    a = a - 1
    x = x - 1
    b = b - 1
    y = y - 1
    cf = a
    cs = b

    if a == b:
        print("YES")
        return
    while x != cf and y != cs:
        cf = cf + 1
        cf = cf % n
        cs = cs + (n - 1)
        cs = cs % n
        if cs == cf:
            print("YES")
            return None
    print("NO")
    return


def __starting_point():
    main()


__starting_point()
