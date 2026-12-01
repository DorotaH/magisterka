s = input()

if not s[0] == s[len(s) - 1]:
    if len(s) % 2 == 1:
        print("First")
    else:
        print("Second")
else:
    if len(s) % 2 == 1:
        print("Second")
    else:
        print("First")
