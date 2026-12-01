n, k = map(int, input().split())
if not n % k == 0:
    print(k * ((n + k - 1) // k))
else:
    print(n + k)
