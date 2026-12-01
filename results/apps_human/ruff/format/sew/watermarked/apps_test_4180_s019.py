n = int(input())
print(1_000 - (n - (n // 1000 * 1000)) if 0 != n % 1000 else 0)
