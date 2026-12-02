def main():
    X, Y, Z = list(map(int, input().split()))
    rest, c = X - Z, 0
    while  rest>0:
        rest=rest-Y-Z
        if rest < 0:
            print(c)
            return
        if rest == 0:
            print(1+c)
            return
        c = c + 1
main()
