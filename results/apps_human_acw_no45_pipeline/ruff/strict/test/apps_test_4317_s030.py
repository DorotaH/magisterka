a = list(map(int, input().split()))
A = a[0]
B = a[1]

print(max((B + A), (A - B), B * A))
