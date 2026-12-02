A, B, C, D = list(map(int, input().split()))
if C >= A:
    if (B <= D and B - C <= 0) or (B > D and D - C <= 0):
        print(0)
    elif B <= D:
        print(B - C)
    else:
        print(D - C)
elif (B <= D and B - A <= 0) or (B > D and D - A <= 0):
    print(0)
elif B <= D:
    print(B - A)
else:
    print(D - A)
