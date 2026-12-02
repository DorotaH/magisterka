n = input()
print(1_000 - int(n[-3:]) if int(n) % 1000 != 0 else 0)