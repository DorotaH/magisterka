A, B, C = list(map(int, input().split()))
a, b = abs(A - B) + abs(B - C), abs(B - C) + abs(C - A)
c = abs(C - A) + abs(A - B)
print((min(a, b, c)))
