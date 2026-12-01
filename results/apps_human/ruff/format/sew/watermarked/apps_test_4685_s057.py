a, b, c = list(map(int, input().split()))
k, d = int(input()), max(a, b, c)
print((a + b + c - d + (d * 2**k)))
