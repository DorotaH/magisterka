x = int(input())

if 6 >= x:
    print((1))
elif 11 >= x:
    print((2))
elif x % 11 == 0:
    print(((x // 11) * 2))
elif (x - (x // 11) * 11) <= 6:
    print(((x // 11) * 2 + 1))
elif (x - (x // 11) * 11) <= 11:
    print(((x // 11) * 2 + 2))
