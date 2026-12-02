r = int(input())

if (r >= 5 and r % 2 == 0) or r < 5:
    print('NO')
else:
    y = int((r - 3) / 2)
    print(1, '', y)
