s = input()
l, e = len(s), (s[0] == s[-1])
print(("First" if (e + l) % 2 else "Second"))
