def main():
    way = input()
    i = 0
    for c in input():
        if way[i] == c:
            i += 1
    print(1 + i)


def __starting_point():
    main()


__starting_point()
