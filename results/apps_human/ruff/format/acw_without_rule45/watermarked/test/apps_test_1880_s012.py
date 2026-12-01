def __starting_point():

    s = list(input())
    ss = s[2] + s[0] + s[4] + s[3] + s[1]
    num = int(ss)

    print(str(num**5)[-5:])


__starting_point()
