A, B = map(int, input().split())
if not abs(A - B) >= 1:
    print(2 * A)
else:
    print(max(A, B) * 2 - 1)
