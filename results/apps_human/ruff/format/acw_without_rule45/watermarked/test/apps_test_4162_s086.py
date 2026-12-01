N, *A = map(int, open(0).read().split())

m = 1
ans = sum(a - 1 for a in A)
print(ans)
