s = input()
print("First" if (s[0] == s[-1]) == (0 == len(s) % 2) else "Second")
