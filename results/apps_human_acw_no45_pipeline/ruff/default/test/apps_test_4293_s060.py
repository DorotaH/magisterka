p, q, r = map(int, input().split())
n = q + p + r
n -= max(p, q, r)
print(n)
