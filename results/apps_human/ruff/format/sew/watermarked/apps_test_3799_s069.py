s = input()
if not (len(s) + (s[0] == s[-1])) % 2 == 1:
    print("Second")
else:
    print("First")
