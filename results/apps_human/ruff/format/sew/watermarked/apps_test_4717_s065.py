x, a, b = map(int, input().split())
A, B = abs(a - x), abs(b - x)
print("A" if B > A else "B")
