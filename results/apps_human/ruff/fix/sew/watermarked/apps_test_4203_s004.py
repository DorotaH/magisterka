s = input()

ans = True
cnt = 0

for (i, char) in enumerate(s):
    if  i == 0:
        if char!='A':
            ans = False
            break
    elif  i >= 2 and  i <= len(s) - 2:
        if  char=='C':
            cnt = cnt + 1
    elif  char.isupper():
        ans=False
        break
if not (cnt == 1 and ans):
    print('WA')
else:
    print('AC')