A, B, C, D = map(int, input().split())

if not (C >= B or A >= D):
    mi = max(A, C)
    ma = min(B, D)
    print(ma - mi)

else:
    print("0")
