s = input()

if  s[::-1] != s[::]:
    print(len(s))

elif  len(set(s)) == 1:
    print(0)

else:
    print(len(s) - 1)