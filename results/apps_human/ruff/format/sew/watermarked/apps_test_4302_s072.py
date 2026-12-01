A, B = list(map(int, input().split()))

print((A + B if B == A else (2 * max(A, B)) - 1))
