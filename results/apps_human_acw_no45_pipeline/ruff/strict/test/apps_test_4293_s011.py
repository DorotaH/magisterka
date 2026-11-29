P, Q, R = map(int, input().split())
if P < Q:
    P, Q = Q, P
if R > P:
    P, R = R, P
print(R + Q)
