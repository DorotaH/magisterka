s = input()
if not ((len(s) % 2) + (s[0] == s[-1])) % 2:
    print("Second")
else:
    print("First")
