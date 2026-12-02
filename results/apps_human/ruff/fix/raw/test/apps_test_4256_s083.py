A,B,C= map(int, input().split())

kei = A*C

if kei <= B:
    print(C)
else:
    print(int(B/A))