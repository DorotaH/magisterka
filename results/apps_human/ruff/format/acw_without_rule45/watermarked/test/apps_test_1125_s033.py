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

a = D
b = 2**64
while 0 < b:
    if (X & b) != 0 and A[0] >= (a | b):
        a |= b
    b >>= 1
if a == 0:
    print((-1))
    return
print((A[0] - a))
