A, B = map(int, input().split())
print(max(A + B, max(B * A, A - B)))
