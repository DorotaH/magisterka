def main():
    A, B, C = list(map(int, input().split()))
    print(("Yes" if B + A - C >= 0 else "No"))


def __starting_point():
    main()


__starting_point()
