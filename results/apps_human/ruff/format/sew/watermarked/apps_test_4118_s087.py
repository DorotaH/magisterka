A, B = (int(x) for x in input().split())
if not (A <= 9 and B <= 9):
    print(-1)
else:
    print(A * B)
