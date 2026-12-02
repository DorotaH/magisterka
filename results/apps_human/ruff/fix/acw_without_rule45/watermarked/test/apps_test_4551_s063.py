A, B, C, D = map(int, input().split())

L = B + A
R = C + D

if R < L:
    print('Left')

elif L == R:
    print('Balanced')

else:
    print('Right')
