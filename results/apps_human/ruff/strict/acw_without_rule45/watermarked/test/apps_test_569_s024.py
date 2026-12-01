_ = input()
s = input()
unique = len(set(s))

if 26 < len(s):
    print(-1)
else:
    print(len(s) - unique)
