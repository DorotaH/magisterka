n, p = map(int, input().split())
l = list(map(int, input().split()))
l.sort()

smalls, tols = [l[i] - i for i in range(n)], [l[i] - i + p - 1 for i in range(p - 1, n)]
smol, tol = max(smalls), min(tols)

out = list(range(smol, tol))
print(len(out))
print(" ".join(map(str, out)))
