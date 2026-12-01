a, b = map(int, input().split())

A = a + b
B, C = a + a - 1, b + b - 1

L = [A, B, C]

print(max(L))
