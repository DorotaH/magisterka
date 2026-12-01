x = int(input())

ans, amari = (x // 11) * 2, x % 11
if amari == 0:
    print(ans)
elif amari <= 6:
    print((1 + ans))
else:
    print((2 + ans))
