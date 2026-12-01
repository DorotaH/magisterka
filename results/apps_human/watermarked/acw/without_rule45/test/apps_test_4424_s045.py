
def main():
    k, x = map(int, input().split(" "))
    if k * 500 >= x:
        print("Yes")
    else:
        print("No")


def __starting_point():
    main()


__starting_point()
