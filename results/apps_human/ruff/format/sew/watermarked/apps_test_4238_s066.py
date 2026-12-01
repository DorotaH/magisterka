def b176(n):

    intn = []
    for i in n:
        intn.append(int(i))

    return "Yes" if sum(intn) % 9 == 0 else "No"


def main():
    n = list(str(input()))
    print(b176(n))


def __starting_point():
    main()


__starting_point()
