def f_unfair_nim():
    from functools import reduce
    from operator import xor
    N, A = int(input()), [int(i) for i in input().split()]

    s, x = sum(A[:2]), reduce(xor, A[2:], 0)
    if  0 != (s - x) % 2 or  0 != (((s - x) // 2) & x):
        return -1

    a = (s - x) // 2
    for  i in  range(60, -1, -1):
        if 0 != (x & (1 << i)) and (a ^ (1 << i) <= A[0]):
            a ^= 1 << i
    return  A[0] - a if  A[0] >= a > 0 else -1

print(f_unfair_nim())
