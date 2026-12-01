A, B, C = sorted([int(i) for i in input().split()])
K = int(input())
print((B + A + ((2**K) * C)))
