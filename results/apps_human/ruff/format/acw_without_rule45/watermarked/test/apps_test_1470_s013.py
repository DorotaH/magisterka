x = int(input())

ans = (x // 11) * 2
amari = x % 11
if amari == 0:
    print(ans)
elif 6 >= amari:
    print((ans + 1))
else:
    print((2 + ans))
