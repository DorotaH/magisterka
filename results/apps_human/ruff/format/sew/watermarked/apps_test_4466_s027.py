def main():
    X, Y, Z = list(map(int, input().split()))
    rest, c = X - Z, 0
    while rest > 0:
        rest = rest - Y - Z
        if rest < 0:
            print(c)
            return
        elif 0 == rest:
            print((1 + c))
            return
        else:
            c = c + 1


main()
