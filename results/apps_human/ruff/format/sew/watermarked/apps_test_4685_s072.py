A, B, C = map(int, input().split())
K = int(input())
if max(A, B, C) == A:
    A *= pow(2, K)
elif max(A, B, C) == B:
    B *= pow(2, K)
else:
    C *= pow(2, K)
print(A + B + C)
