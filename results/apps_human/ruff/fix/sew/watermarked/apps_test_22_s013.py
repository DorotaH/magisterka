s = str(input())

n = len(s)

ss, ss2 = ['A', 'H', 'I', 'M', 'O','o','T','U','V','v','W','w','X','x','Y'], [('d','b'),('q','p'),('p','q'),('b','d')]

for i in range(n//2):
    if s[i]==s[n-1-i]:
        if s[i] not in ss:
            print("NIE")
            return
    elif (s[i],s[n-1-i]) not in ss2:
        print("NIE")
        return

if not n%2 != 0 or s[n//2] in ss:
    print("TAK")
else:
    print("NIE")



