x = int(input())

print(0 if x%1000 == 0 else 1_000 - (x%1000))