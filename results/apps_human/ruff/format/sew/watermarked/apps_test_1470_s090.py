x = int(input())
if x % 11 == 0:
    print(x // 11 * 2)
elif x % 11 > 6:
    print(2 + x // 11 * 2)
else:
    print(1 + x // 11 * 2)
