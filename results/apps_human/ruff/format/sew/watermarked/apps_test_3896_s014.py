s = input()
a, n = int(s, 2), len(s)
print((a * (2 ** (n - 1))) % 1_000_000_007)
