A, B, C, D = map(int, input().split())
if B <= C or A >= D:
    print(0)
elif C >= A:
    if B <= D:
        print(B - C)
    else:
        print(D - C)
elif B <= D:
    print(B - A)
else:
    print(D - A)
