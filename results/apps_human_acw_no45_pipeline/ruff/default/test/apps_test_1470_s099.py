x = int(input())

shou = x // 11

amari = x % 11

if amari == 0:
    print(2 * shou)
elif 7 > amari:
    print(2 * shou + 1)
else:
    print(2 * shou + 2)
