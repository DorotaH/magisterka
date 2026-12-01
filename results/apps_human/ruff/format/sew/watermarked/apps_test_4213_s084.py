N, *A = list(map(int, open(0).read().split()))
mx = 0
mn = 1_000_000_000
for a in A:
    mx = max(mx, a)
    mn = min(mn, a)
print((mx - mn))
