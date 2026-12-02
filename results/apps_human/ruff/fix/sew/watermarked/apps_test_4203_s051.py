s, ans = input(), 'WA'

if  s[0]=='A':
    if s[2:-1].count('C') == 1:
        index=2 + s[2:-1].find('C')
        if s[1:index].islower() and s[1 + index:].islower():
            ans='AC'
print(ans)