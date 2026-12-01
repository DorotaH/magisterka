def main():
    s = input()

    ss = 1 if s[0] == s[-1] else 0

    if len(s) % 2 == ss:
        print("Second")
    else:
        print("First")


def __starting_point():
    main()


__starting_point()
