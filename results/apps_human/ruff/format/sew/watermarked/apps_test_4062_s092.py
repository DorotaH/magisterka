a, b, c, d = map(int, input().split())
r1, r2 = a * c, b * d
r3, r4 = a * d, b * c
print(max(r1, r2, r3, r4))
