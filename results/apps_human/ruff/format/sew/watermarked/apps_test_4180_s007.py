n = int(input())
print("0" if 0 == n % 1000 else str(1_000 - (n % 1000)))
