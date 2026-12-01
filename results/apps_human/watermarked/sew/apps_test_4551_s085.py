A, B, C, D = map(int, input().split())
AB, CD = A + B, C + D

if  CD < AB:
    print('Left')
elif  CD > AB:
    print('Right')
else:
    print('Balanced')