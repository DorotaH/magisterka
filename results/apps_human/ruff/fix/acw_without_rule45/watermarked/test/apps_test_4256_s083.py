A, B, C = map(int, input().split())

kei = C * A

if kei <= B:
    print(C)
else:
    print(int(B / A))
