n = int(input())
print(0 if not n % 1_000 else 1_000 - (n % 1000))
