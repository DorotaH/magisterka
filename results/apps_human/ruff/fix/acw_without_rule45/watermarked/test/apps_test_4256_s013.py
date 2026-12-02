A, B, C = map(int, input().split())

if B // A < 0:
    print('0')
elif C <= B // A:
    print(C)
else:
    print(B // A)
