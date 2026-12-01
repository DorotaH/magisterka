s = input()
if ((s[0] == s[-1]) + (len(s) % 2)) % 2:
    print("First")
else:
    print("Second")
