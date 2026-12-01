P, Q, R = [int(i) for i in input().split()]

print((sum([P, Q, R], 0) - max(P, Q, R)))
