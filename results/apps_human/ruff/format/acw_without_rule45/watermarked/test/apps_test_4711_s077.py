a, b, c = map(int, input().split())

A = a + b
B = b + c
C = a + c

print(min(A, B, C))
