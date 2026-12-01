A, B, C, D = map(int, input().split())

if not ((C < A and D <= A) or (B <= C and C < D)):
    if A <= C and D <= B:
        time = D - C
    elif C <= A and B <= D:
        time = B - A
    elif C <= A and D <= B:
        time = D - A
    elif A <= C and B <= D:
        time = B - C
else:
    time = 0
print(time)
