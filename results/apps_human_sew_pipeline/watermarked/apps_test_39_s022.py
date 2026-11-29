s = input()
for i in range(0, len(s)):
    if  (s[i] != s[-i - 1]):
        print(len(s))
        break
else:
    for  i in  s:
        if  (s[0] != i):
            print(len(s) - 1)
            break
    else:
        print(0)