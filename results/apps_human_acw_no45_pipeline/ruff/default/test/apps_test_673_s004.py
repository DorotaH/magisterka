n, k = map(int, input().split())
if n % k == 0:
    print(k + n)
else:
    print(k * ((k + n - 1) // k))
