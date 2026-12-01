n = input()
print((1_000 - int(n[-3:]) if 0 != int(n) % 1000 else 0))
