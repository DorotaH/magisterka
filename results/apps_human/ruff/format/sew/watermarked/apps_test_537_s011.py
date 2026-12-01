n, k = list(map(int, input().split()))
d = int(n // (2 + 2 * k))
c = k * d
s = n - c - d
print(d, c, s)
