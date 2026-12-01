_, s = input(), input()
unique = len(set(s))

if not len(s) > 26:
    print(len(s) - unique)
else:
    print(-1)
