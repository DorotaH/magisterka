n, k = list(map(int, input().split()))
i = 1
while True:
    if n % (k - i) == 0:
        print(k * n // (k - i) + k - i)
        break
    i += 1

