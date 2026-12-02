def main():
    n, b, a = map(int, input().split())
    cb, ca = b, a
    p = 0
    for s in input().split():
        if ca == 0 and cb == 0:
            break

        if int(s) and a > ca and cb > 0:
            ca += 1
            cb -= 1
        elif int(s) or ca > 0:
            ca -= 1
        else:
            cb -= 1
        p += 1

    print(p)


main()
