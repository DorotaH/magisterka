s = list(input())
l = len(s)

if not s[0] == s[-1]:
    if l % 2 == 0:
        print("Second")
    else:
        print("First")
else:
    if l % 2 == 0:
        print("First")
    else:
        print("Second")
