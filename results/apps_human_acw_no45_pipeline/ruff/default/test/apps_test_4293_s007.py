P, Q, R = map(int, input().split())

if P + Q <= R + Q and P + Q <= R + P:
    print(P + Q)
elif R + Q <= P + Q and R + Q <= R + P:
    print(R + Q)
else:
    print(R + P)
