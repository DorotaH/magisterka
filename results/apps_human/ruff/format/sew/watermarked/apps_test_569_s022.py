n, s = int(input()), input()
print(n - len(set(s)) if n <= 26 else -1)
