x = int(input())
if 6 >= x:
    print((1))
    return
elif 7 < x <= 11:
    print((2))
    return
else:
    n = x // 11
    if x - 11 * n == 0:
        print((2 * n))
        return
    elif x - 11 * n <= 6:
        print((2 * n + 1))
    else:
        print((2 * n + 2))
