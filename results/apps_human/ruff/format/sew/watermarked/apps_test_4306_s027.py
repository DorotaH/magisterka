A, B, C, D = map(int, input().split())

if not (B <= C or D <= A):
    min_n = max(A, C)
    max_n = min(B, D)
    print(max_n - min_n)
else:
    print(0)
