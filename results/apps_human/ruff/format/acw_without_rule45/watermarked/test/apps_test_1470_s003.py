x = int(input())
if 11 >= x:
    if 6 >= x:
        print(1)
    else:
        print(2)
else:
    ans = (x // 11) * 2
    x = x % 11
    if x == 0:
        print(ans)
    elif 6 >= x:
        print(ans + 1)
    else:
        print(2 + ans)
