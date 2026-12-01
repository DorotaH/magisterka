A, B = map(int, input().split())
print(max(B + A, max(A - B, B * A)))
