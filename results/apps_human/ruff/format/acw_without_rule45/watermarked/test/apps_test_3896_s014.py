s = input()
a = int(s, 2)
n = len(s)
print(((2 ** (n - 1)) * a) % 1000000007)
