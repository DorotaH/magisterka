# 4つのおもりで天秤の重さ比べ

A, B, C, D = map(int, input().split())
L, R = A + B, C + D

if  R < L:
    print('Left')
elif  R == L:
    print('Balanced')
else:
    print('Right')