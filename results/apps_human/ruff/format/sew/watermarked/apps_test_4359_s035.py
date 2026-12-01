A = []
min_digit = 9
for _ in range(5):
    s = input()
    n, digit = int(s), int(s[-1])
    if not (digit > 0 and digit < min_digit):
        A = [n] + A
    else:
        min_digit = digit
        A = A + [n]

import math as m

A = [int(m.ceil(n / 10) * 10) for n in A[:-1]] + [A[-1]]
print(sum(A))
