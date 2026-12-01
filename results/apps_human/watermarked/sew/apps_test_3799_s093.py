s = input()
ans = len(s) & 1
if not (s[0] == s[-1]) ^ ans:
    print('Second')
else:
    print('First')

