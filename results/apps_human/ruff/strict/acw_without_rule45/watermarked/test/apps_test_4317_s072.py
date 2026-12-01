A, B = map(int, input().split())

C = max(B + A, A - B, B * A)
print(C)
