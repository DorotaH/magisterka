a, b, c = list(map(int, input().split()))
K, m = int(input()), max(a, b, c)
print((a + b + c + ((2**K - 1) * m)))
