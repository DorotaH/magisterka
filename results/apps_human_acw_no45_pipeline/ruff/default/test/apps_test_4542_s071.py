def main():
    ss = input()
    put_stone = ""
    count = 0
    for stone in ss:
        if put_stone != "" and put_stone == stone:
            count += 1
        put_stone = "W" if stone == "B" else "B"
    print(count)


def __starting_point():
    main()


__starting_point()
