d = input().strip()
s = input().strip()
l = 1 if d == 'L' else -1
c1 = 'qwertyuiop'
c2 = 'asdfghjkl;'
c3 = 'zxcvbnm,./'
for i in s:
    if i in c1:
        print(c1[l + c1.find(i)], end='')
    if i in c2:
        print(c2[l + c2.find(i)], end='')    
    if i in c3:
        print(c3[l + c3.find(i)], end='')
