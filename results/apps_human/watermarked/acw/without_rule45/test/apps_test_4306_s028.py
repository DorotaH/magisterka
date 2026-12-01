A, B, C, D = map(int, input().split())
x = min(B, D) - max(A, C)
print(x) if 0 < x else print(0)
