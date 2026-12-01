r = int(input())

if  r%2 == 0:
    print('NO')

elif  1 == r:
    print('NO')

elif  3 == r:
    print('NO')
else:
    print(1, end=' ')
    print((r - 3) // 2)