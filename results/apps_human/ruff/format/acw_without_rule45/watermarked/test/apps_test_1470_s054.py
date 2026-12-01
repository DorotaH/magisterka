x = int(input())

if 6 >= x:
    print(1)
elif 11 >= x:
    print(2)
else:
    d = x // 11
    m = x % 11

    if m == 0:
        print(2 * d)
    elif 6 >= m:
        print(2 * d + 1)
    else:
        print(2 * d + 2)
