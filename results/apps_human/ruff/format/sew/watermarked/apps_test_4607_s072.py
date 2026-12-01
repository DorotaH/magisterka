def mapt(fn, *args):
    return tuple(map(fn, *args))


def Input():
    return mapt(int, input().split(" "))


def main():
    a, b = Input()

    if not a - b <= 0:
        print(a - 1)
    else:
        print(a)


main()
