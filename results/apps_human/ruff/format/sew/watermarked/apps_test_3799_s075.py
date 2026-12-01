s = input()
if not ((len(s) % 2 == 0 and s[0] == s[-1]) or (len(s) % 2 != 0 and s[0] != s[-1])):
    print("Second")
else:
    print("First")
