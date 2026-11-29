A, B, C, D = map(int, input().split())

if C >= A and B >= D: 
    print(D - C)
    return

if C <= A and B <= D: 
    print(B - A)
    return


if (C >= A and B >= C and B <= D): 
    print(B - C)
    return

if C <= A and A <= D and B >= D: 
    print(D - A)
    return

if B <= C or A >= D: 
    print(0)
    return
