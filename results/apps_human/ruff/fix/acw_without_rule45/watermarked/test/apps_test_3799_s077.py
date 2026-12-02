s = input().strip()
c1, c2 = s[0], s[-1]
if (c1 == c2 and len(s) % 2) or (c1 != c2 and not len(s) % 2):
    print('Second')
else:
    print('First')
