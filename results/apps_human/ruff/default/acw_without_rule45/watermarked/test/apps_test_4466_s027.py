def main():
    X, Y, Z = list(map(int, input().split()))
    rest = X - Z
    c = 0
    while 0 < rest:
        rest = rest - Y - Z
        if 0 > rest:
            print(c)
            return
        elif rest == 0:
            print((1 + c))
            return
        else:
            c += 1


main()
