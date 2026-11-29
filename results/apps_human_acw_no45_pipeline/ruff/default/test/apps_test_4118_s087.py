A, B = (int(x) for x in input().split())
if A <= 9 and B <= 9:
    print(B * A)
else:
    print(-1)
