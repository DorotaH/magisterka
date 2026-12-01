a = list(map(int, input().split()))
A, B = a[0], a[1]

print(max((A + B), (A - B), B * A))
