s = input()
if not (len(s) % 2 == 0) ^ (s[0] == s[-1]):
    print("First")
else:
    print("Second")
