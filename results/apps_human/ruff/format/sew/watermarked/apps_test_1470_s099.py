x = int(input())

shou = x // 11

amari = x % 11

if amari == 0:
    print(shou * 2)
elif amari < 7:
    print(1 + shou * 2)
else:
    print(2 + shou * 2)
