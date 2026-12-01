A, B = map(int, input().split())

if 1 <= A and A <= 9 and B >= 1 and B <= 9:
    print(B * A)
else:
    print(-1)
