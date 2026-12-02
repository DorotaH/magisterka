n = int(input())
print(1_000 - (n % 1000) if n % 1000 != 0 else 0)