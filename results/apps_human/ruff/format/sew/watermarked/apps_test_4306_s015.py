A, B, C, D = [int(i) for i in input().split()]

t1, t2 = max(A, C), min(B, D)

print((max(0, t2 - t1)))
