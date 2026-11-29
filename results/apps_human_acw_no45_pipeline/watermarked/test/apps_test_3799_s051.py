s = input()
a = len(s) - 3 if (s[0] == s[len(s) - 1]) else len(s) - 2
if (a % 2 == 0):
    print("Second")
else:
    print("First")
