A, B, C, D = list(map(int, input().split()))

while A > 0 and C > 0:
    C -= B
    if C <= 0:
        print("Yes")
    else:
        A -= D
        if A > 0:
            continue
        print("No")
    break
