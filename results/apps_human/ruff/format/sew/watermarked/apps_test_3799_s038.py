s = input()
l = len(s)

if not ((s[0] == s[-1] and l % 2 == 0) or (s[0] != s[-1] and l % 2 != 0)):
    print("Second")
else:
    print("First")
