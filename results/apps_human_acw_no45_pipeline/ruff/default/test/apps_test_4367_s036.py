n, k = map(int, input().split())
if 10 <= n:
    print(k)
else:
    print(k + 100 * (10 - n))
