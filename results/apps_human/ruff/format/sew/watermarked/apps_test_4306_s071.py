# min(B, D)-max(A, C)
A, B, C, D = map(int, input().split())
if not min(B, D) >= max(A, C):
    print(0)
else:
    print(min(B, D) - max(A, C))
