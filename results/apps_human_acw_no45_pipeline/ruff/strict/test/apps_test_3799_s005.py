s = input()
a = 1 if s[0] == s[-1] else 0
if (len(s) - a) % 2 == 0:
    print("Second")
else:
    print("First")
