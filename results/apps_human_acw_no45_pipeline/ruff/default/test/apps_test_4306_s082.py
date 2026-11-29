A, B, C, D = map(int, input().split())
if B < C or A > D:
    print(0)
elif B <= D and C <= A:
    print(B - A)
elif B < D:
    print(B - C)
elif C >= A:
    print(D - C)
else:
    print(D - A)
