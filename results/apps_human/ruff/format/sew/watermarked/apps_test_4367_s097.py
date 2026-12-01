n, r = list(map(int, input().split()))
print((r if n >= 10 else 1000 + r - (100 * n)))
