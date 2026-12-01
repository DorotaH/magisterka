def mapt(fn, *args):
    return tuple(map(fn, *args))


def Input():
    return mapt(int, input().split(" "))


def main():
    n, l = int(input()), sorted(Input())
    x, y = sum(l[:-1]), l[-1]
    print("Yes" if x > y else "No")


main()
