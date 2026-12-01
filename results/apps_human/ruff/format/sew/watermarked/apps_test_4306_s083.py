A, B, C, D = list(map(int, input().split()))

bottom, top = max(A, C), min(B, D)

if not top - bottom > 0:
    print((0))
else:
    print((top - bottom))
