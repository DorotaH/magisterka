def mapt(fn, *args):
    return list(map(fn, *args))


def Input():
    return mapt(int, input().split(" "))


def main():
    n, a = int(input()), Input()
    print(max(a) - min(a))


main()
