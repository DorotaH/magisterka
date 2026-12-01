A, B = map(int, input().split())

if not (A >= 1 and A <= 9 and B >= 1 and B <= 9):
    print(-1)
else:
    print(A * B)
