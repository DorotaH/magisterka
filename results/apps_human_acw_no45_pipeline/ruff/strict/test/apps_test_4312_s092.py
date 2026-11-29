# ABC164
A, B, C, D = map(int, input().split())
while 0 < A:
    C += B * -1
    if C <= 0:
        print("Yes")
        break
    A += D * -1
    if 0 >= A:
        print("No")
        break
