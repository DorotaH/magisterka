A, B = map(int, input().split())
if (A <= 9 and 1 <= A and B <= 9 and B >= 1):
    print(int(B * A))
else:
    print(-1)
