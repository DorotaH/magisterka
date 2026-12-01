# 083_a
A, B, C, D = list(map(int, input().split()))
if (
    (1 <= A and A <= 10)
    and (B >= 1 and B <= 10)
    and (1 <= C and C <= 10)
    and (1 <= D and 10 >= D)
):
    L = B + A
    R = C + D
    if R < L:
        print("Left")
    elif L == R:
        print("Balanced")
    elif R > L:
        print("Right")
