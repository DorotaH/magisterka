p = 1_000_000_007

s = input()

print(int(s, 2) * (2 ** (len(s) - 1)) % p)
