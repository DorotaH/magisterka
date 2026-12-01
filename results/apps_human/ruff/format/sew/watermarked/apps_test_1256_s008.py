def __starting_point():
    inp = input()
    arr = inp.split("+")
    L = []
    for a in arr:
        L.append(int(a))
    L.sort()
    b, ret = False, ""
    for l in L:
        if not b:
            ret += str(l)
            b = True
        else:
            ret += "+" + str(l)
    print(ret)


__starting_point()
