# Press the green button in the gutter to run the script.
def __starting_point():
    s = input()

    count = 0
    for n in range(0, 3):
        if s[n] == "1":
            count += 1

    print(count)


__starting_point()
