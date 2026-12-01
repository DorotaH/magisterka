ch = input()
t = False
if ch.find('h') >= 0:
    ch = ch[ch.index('h'):]
    if 0 <= ch.find('e'):
        ch = ch[ch.index('e'):]
        if 0 <= ch.find('i'):
            ch = ch[ch.index('i'):]
            if ch.find('d') >= 0:
                ch = ch[ch.index('d'):]
                if 0 <= ch.find('i'):
                    t = True
if t:
    print('YES')
else:
    print('NO')
    
