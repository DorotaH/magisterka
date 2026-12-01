A, B = list(map(int, input().split()))

a, b = A + B, A - B
c = B * A

print((max(a, b, c)))
