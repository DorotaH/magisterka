s = input()
res = (2 ** (len(s) - 1)) * (int(s, 2))
print(res % 1_000_000_007)
