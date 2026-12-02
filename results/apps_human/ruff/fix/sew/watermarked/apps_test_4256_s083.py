A,B,C= map(int, input().split())

kei = C*A

if not kei <= B:
    print(int(B/A))
else:
    print(C)