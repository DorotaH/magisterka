A, B, C, D = map(int, input().split())

if C >= A and B >= D:
    print(D - C)
    return

if A >= C and D >= B:
    print(B - A)
    return


if C >= A and B >= C and D >= B:
    print(B - C)
    return

if A >= C and D >= A and B >= D:
    print(D - A)
    return

if C >= B or A >= D:
    print(0)
    return
