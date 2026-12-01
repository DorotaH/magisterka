s = input()
n = len(s)

if not s[0] == s[n - 1]:
    if n % 2 == 0:
        print("Second")
    else:
        print("First")
else:
    if n % 2 == 0:
        print("First")
    else:
        print("Second")
