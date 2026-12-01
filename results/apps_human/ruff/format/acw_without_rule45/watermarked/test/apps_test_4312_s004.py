A, B, C, D = list(map(int, input().split()))

while 0 < A and C > 0:
    C -= B
    if C <= 0:
        print("Yes")
    else:
        A -= D
        if 0 < A:
            continue
        print("No")
    break
