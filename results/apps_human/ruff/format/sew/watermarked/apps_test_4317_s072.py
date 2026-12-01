A, B = map(int, input().split())

C = max(A + B, A - B, B * A)
print(C)
