s = input()
print("Second" if ((0 == len(s) % 2) ^ (s[0] == s[-1])) else "First")
