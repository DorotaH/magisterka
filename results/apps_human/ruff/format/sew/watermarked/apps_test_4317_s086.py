a, b = list(map(int, input().split()))

i, j = a + b, a - b
k = b * a

print((max(i, j, k)))
