A, B, C, D = map(int, input().split())

while 0 < A and B > 0:
    C -= B
    if C <= 0:
        print("Yes")
        break
    A -= D
    if 0 >= A:
        print("No")
        break
