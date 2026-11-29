s = input()
if s[0] != 'A':
    print('WA')
    return
if 'C' not in s[2:len(s) - 1]:
    print('WA')
    return
cnt = sum(bool(i.isupper())
      for i in s)
if cnt != 2:
    print('WA')
    return
print('AC')
