n = int(input())
k = (n // 2) * (1 + n // 2)
print(k if 0 == n % 2 else k + ((n + 1) // 2))
