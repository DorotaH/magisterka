n = int(input())
if n == 1:
    print(1)
else:
    kisu = n // 2 if n % 2 == 0 else n // 2 + 1
    print(kisu / n)
