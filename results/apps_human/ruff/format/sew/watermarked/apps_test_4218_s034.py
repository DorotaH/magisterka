n = int(input())
if not n == 1:
    if n % 2 == 0:
        kisu = n // 2
    else:
        kisu = n // 2 + 1
    print(kisu / n)
else:
    print(1)
