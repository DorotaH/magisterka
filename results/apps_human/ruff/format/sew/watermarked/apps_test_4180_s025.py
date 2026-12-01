x = int(input())

print(0 if 0 == x % 1000 else 1_000 - (x % 1000))
