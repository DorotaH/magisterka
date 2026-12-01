import random

N = int(input())
A = list(map(int, input().split()))

S = A[1] + A[0]
X = 0
for a in A[2:]:
    X ^= a

D = (S - X) >> 1
if S != (D << 1) + X or A[0] < D or (X & D) != 0:
    print((-1))
    return

a = 0
b = 2**64
while 0 < b:
    if (D & b) != 0:
        a |= b
    elif (X & b) != 0:
        if (a | b | D & (b - 1)) <= A[0]:
            a |= b
    b >>= 1
if a == 0:
    print((-1))
    return
print((A[0] - a))
