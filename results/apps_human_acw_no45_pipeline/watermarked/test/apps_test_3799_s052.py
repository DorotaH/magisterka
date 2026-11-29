s = (input())
l = len(s)
e = (s[0] == s[-1])
print(("First" if (l + e) % 2 else "Second"))
