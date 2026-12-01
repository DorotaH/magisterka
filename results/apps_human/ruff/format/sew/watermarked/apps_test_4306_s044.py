A, B, C, D = map(int, input().split())
if B <= C or D <= A:
    print(0)
elif C >= A:
    if not D >= B:
        print(D - C)
    else:
        print(B - C)
elif A > C:
    if not D >= B:
        print(D - A)
    else:
        print(B - A)
