#ABC164
A, B, C, D = map(int, input().split())
while A > 0:
    C += B * -1
    if C <= 0:
        print('Yes')
        break
    A += D * -1
    if A <= 0:
        print('No')
        break
