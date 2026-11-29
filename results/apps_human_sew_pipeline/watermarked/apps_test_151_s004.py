st = input()
k = 0
i = 0
while i<len(st):
    if (st[i] in ['a', 'e', 'i', 'o', 'u']):
        k = 0
    else:
        if k < 3:
            k += 1
    if  k == 3:
        if not(st[i] == st[i-1] == st[i-2]):
            st = st[0:i] + ' ' + st[i::]
            k = 1
            i = i + 1
    i += 1
print(st)
    