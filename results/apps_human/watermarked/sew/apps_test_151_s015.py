s = input()
fl = False
l1 = l2 = ''
l = 0
gl = {'a', 'e', 'i', 'o', 'u'}
for i in range(len(s)):
    if not s[i] in gl:
        if l2 == '': 
            l2 = s[i]
            continue
        elif l1 == '':
            l1 = s[i]
            continue
        elif s[i] == l2 and s[i] == l1:
            continue
        else:
            print(s[l:i] + ' ', end = '')
            l1 = ''
            l2 = s[i]
            l = i
    else:
        l1 = ''
        l2 = ''
print(s[l:])