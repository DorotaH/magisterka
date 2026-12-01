def main():
    A, B = list(map(int, input().split()))
    ans = max(A + B, A - B, B * A)
    print(ans)


def __starting_point():
    main()


__starting_point()
