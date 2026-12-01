n, k = map(int, input().split())
for i in range(k - 1, 0, -1):
    if 0 == n % i:
        print((n // i) * k + i)
        break
