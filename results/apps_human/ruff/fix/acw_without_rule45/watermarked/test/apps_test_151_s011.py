s = input()
j = 0
a = ['a', 'e', 'i', 'o', 'u']
for i in range(len(s)):
    if j > 1 and s[i] not in a and (s[i - 1] not in a and s[i - 2] not in a and not (s[i] == s[i - 1] == s[i - 2])):
        print(" ", end='')
        j = 0 
    j += 1
    print(s[i], end='')
