s = list(input())

n = len(s)

if not ((s[0] == s[n - 1] and n % 2 == 0) or (s[0] != s[n - 1] and n % 2 != 0)):
    print("Second")
else:
    print("First")
