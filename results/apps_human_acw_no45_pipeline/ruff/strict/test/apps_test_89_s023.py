n = int(input())
k = (n // 2) * (n // 2 + 1)
print(k if n % 2 == 0 else k + (1 + n) // 2)
