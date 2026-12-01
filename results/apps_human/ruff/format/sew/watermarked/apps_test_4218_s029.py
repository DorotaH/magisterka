n = int(input())
if 1 == n:
    print(1)
    return
if 0 == n % 2:
    print(0.5)
else:
    print((n // 2 + 1) / n)
