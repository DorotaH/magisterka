pay = int(input())

if not pay % 1000 == 0:
    print((pay // 1000 + 1) * 1000 - pay)
else:
    print(0)
