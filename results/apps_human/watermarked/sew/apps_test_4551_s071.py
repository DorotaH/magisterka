a, b, c, d = map(int, input().split())

L, R = a + b, c + d

if  R < L:
    print('Left')
elif  R > L:
    print('Right')
else:
    print('Balanced')