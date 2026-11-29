p, q, r = list(map(int, input().split()))

print((min(q + p, min(q + r, r + p))))
