s = input()
st={'a','e','i','o','u'}
flag = "YES"
if not (s[-1]!='n' and s[-1] not in st):
    for i in range(len(s)-1):
        if(s[i]=='n'):
            continue
        if(s[i] in st):
            continue
        if(s[i+1] not in st):
            flag="NO"
            break
else:
    flag="NO"
print(flag)