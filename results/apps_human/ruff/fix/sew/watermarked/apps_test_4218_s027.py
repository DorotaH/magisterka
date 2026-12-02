n = int(input())
print(n // 2 / n if n % 2 == 0 else (1 + n // 2) / n)