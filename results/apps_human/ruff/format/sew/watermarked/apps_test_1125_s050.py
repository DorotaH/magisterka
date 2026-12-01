import random

N, A = int(input()), list(map(int, input().split()))

S, X = A[0] + A[1], 0
for a in A[2:]:
    X ^= a

D = (S - X) >> 1
if S != X + (D << 1) or A[0] < D or (X & D) != 0:
    print((-1))
    return

a, b = 0, 2**64
while b > 0:
    if 0 != (D & b):
        a |= b
    elif 0 != (X & b):
        if (a | b | D & (b - 1)) <= A[0]:
            a |= b
    b >>= 1
if a == 0:
    print((-1))
    return
print((A[0] - a))
