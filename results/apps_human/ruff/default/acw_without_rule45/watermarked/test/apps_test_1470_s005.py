x = int(input())

if 7 <= x <= 11:
    print(2)
elif 6 >= x:
    print(1)
else:
    a, b = divmod(x, 11)
    if b == 0:
        print(2 * a)
    elif 6 >= b:
        print(2 * a + 1)
    else:
        print(2 * a + 2)
