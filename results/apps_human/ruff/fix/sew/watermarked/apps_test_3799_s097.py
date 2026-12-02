s = input()
if  (s[-1] == s[0] and  len(s) % 2 == 0) or (s[-1] != s[0] and len(s) %2 == 1):
    print('First')
else:
    print('Second')