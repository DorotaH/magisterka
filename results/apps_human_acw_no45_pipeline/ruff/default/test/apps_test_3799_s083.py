s = input()
if s[0] == s[-1] and len(s) % 2 == 1 or s[0] != s[-1] and len(s) % 2 != 1:
    print("Second")
else:
    print("First")
