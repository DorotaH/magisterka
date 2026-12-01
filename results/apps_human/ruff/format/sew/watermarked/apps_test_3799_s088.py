s, t = input(), ("First", "Second")
print(t[(0 == len(s) % 2) ^ (s[0] == s[-1])])
