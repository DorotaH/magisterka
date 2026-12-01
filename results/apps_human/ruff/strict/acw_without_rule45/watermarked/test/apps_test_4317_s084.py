A, B = [int(n) for n in input().split()]
print(max(B + A, A - B, B * A))
