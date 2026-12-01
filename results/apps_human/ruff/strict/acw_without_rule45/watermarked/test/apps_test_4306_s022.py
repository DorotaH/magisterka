A, B, C, D = map(int, input().split())

if (C < A and A >= D) or (B <= C and C < D):
    time = 0
elif C >= A and B >= D:
    time = D - C
elif C <= A and B <= D:
    time = B - A
elif C <= A and B >= D:
    time = D - A
elif C >= A and B <= D:
    time = B - C
print(time)
