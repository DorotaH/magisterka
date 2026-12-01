n, k = map(int, input().split())
minn = 10**9
for m in range(1, k):
    if 0 == n % m:
        if minn > ((n // m) * k) + m:
            minn = ((n // m) * k) + m
print(minn)
