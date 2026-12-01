s = input().strip()
l = len(s)

if not (l + (s[0] == s[-1])) % 2:
    print("Second")
else:
    print("First")
