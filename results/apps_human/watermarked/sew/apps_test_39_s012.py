s = input()

if  s[::-1] != s[::]:
    print(len(s))

elif  1 == len(set(s)):
    print(0)

else:
    print(len(s) - 1)