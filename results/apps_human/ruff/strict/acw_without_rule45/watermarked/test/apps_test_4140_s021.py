s = input()
n = len(s)
c = sum(bool(int(s[i]) % 2 == i % 2) for i in range(n))
print(min(c, n - c))
