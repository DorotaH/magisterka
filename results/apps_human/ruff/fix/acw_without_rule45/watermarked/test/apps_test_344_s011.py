s = input()
st = {'a', 'e', 'i', 'o', 'u'}
flag = "YES"
if (s[-1] != 'n' and s[-1] not in st):
    flag = "NO"
else:
    for i in range(len(s) - 1):
        if (s[i] == 'n'):
            continue
        if (s[i] in st):
            continue
        if (s[i + 1] not in st):
            flag = "NO"
            break
print(flag)
