n, m = list(map(int, input().split()))
q, r = divmod(n, m)
print((str(1 + q) + " ") * r, (str(q) + " ") * (m - r))
