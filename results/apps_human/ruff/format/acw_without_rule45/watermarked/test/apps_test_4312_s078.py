A, B, C, D = map(int, input().split())
while 0 < A and C > 0:
    C = C - B
    if C <= 0:
        print("Yes")
        break
    else:
        A = A - D
        if 0 >= A:
            print("No")
            break
