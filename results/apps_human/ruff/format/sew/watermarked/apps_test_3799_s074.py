s = input()
if not s[0] == s[-1]:
    print(("Second", "First")[len(s) % 2])
else:
    print(("First", "Second")[len(s) % 2])
