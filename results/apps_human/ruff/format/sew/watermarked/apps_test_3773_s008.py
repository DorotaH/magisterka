import sys

read = sys.stdin.buffer.read
readline = sys.stdin.buffer.readline
readlines = sys.stdin.buffer.readlines

import numpy as np

N = int(readline())
AK = np.array(read().split(), np.int32)

A = AK[::2]
K = AK[1::2]

G = 0

for t in range(50000):
    q = A // K
    r = A % K
    q += 1
    r += (-r) % q
    A -= r
    if 0 == t % 1000:
        ind = 0 != r
        if np.count_nonzero(~ind):
            G ^= np.bitwise_xor.reduce(A[~ind] // K[~ind])
            A = A[ind]
            K = K[ind]
            if len(A) == 0:
                break

if G:
    answer = "Takahashi"
else:
    answer = "Aoki"
print(answer)
