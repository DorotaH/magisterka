n = int(input())

change = 0 if n % 1000 == 0 else (int(n / 1000) + 1) * 1000 - n
print(change)
