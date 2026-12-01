a, b, c = map(int, input().split())

A, B = a + b, b + c
C = c + a

print(min(A, B, C))
