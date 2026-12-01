s = input()
if s[0] == s[-1]:
    rem = 3
else:
    rem = 2
if not (len(s) - rem) % 2 == 0:
    print("First")
else:
    print("Second")
