A, B = map(int, input(). split())

x, y = A + B, A - B
z = B * A
print(max(x, y, z))