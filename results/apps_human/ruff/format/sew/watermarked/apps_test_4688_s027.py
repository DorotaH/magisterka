n, k = map(int, input().split())
if not n == 1:
    print(k * (k - 1) ** (n - 1))
else:
    print(k)
