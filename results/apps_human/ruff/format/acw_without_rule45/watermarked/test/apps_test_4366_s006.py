# 057_a
A, B = list(map(int, input().split()))

if (0 <= A & A <= 23) & (0 <= B & B <= 23):
    if (B + A) > 24:
        print(((B + A) - 24))
    elif (B + A) == 24:
        print((0))
    else:
        print((B + A))
