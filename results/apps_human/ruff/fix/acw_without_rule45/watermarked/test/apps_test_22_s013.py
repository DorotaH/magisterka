s = str(input())

n = len(s)

ss = ['A', 'H', 'I', 'M', 'O', 'o', 'T', 'U', 'V', 'v', 'W', 'w', 'X', 'x', 'Y']
ss2 = [('d', 'b'), ('q', 'p'), ('p', 'q'), ('b', 'd')]

for i in range(n // 2):
    if s[i] == s[n - 1 - i]:
        if s[i] not in ss:
            print("NIE")
            return
    elif (s[i], s[n - 1 - i]) not in ss2:
        print("NIE")
        return

if (n % 2 != 0 and s[n // 2] in ss) or n % 2 == 0:
    print("TAK")
else:
    print("NIE")



