W, A, B = [int(i) for i in input().split()]

if B <= A <= W + B or B <= W + A <= W + B or A <= B <= W + A or A <= W + B <= W + A:
    print((0))
elif W + A <= B:
    print((B - (W + A)))
else:
    print((A - (W + B)))
