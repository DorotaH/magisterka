n = int(input())
a = []
a += [list(input())]
if  (n>1):
    a += [list(input())]
if  (n>2):
    a += [list(input())]
i = 1
while (i<1000):
    s=list(str(i))
    if  (n == 1):
        if (s[0] in a[0]):
            i = i + 1
            continue
    if  (n == 2):
        if (1 == len(s) and (s[0] in a[0] or s[0] in a[1])):
            i = i + 1
            continue
        if (2 == len(s) and (
            (s[0] in a[0] and s[1] in a[1]) or
            (s[0] in a[1] and s[1] in a[0]))):
            i = i + 1
            continue
    if  (n == 3):
        if (1 == len(s) and (s[0] in a[0] or s[0] in a[1] or s[0] in a[2])):
            i = i + 1
            continue
        if (2 == len(s) and (
            (s[0] in a[0] and s[1] in a[1]) or
            (s[0] in a[0] and s[1] in a[2]) or
            (s[0] in a[1] and s[1] in a[0]) or
            (s[0] in a[1] and s[1] in a[2]) or
            (s[0] in a[2] and s[1] in a[0]) or
            (s[0] in a[2] and s[1] in a[1]))):
            i = i + 1
            continue
        if (3 == len(s) and (
            (s[0] in a[0] and s[1] in a[1] and s[2] in a[2]) or
            (s[0] in a[0] and s[1] in a[2] and s[2] in a[1]) or
            (s[0] in a[1] and s[1] in a[0] and s[2] in a[2]) or
            (s[0] in a[1] and s[1] in a[2] and s[2] in a[0]) or
            (s[0] in a[2] and s[1] in a[0] and s[2] in a[1]) or
            (s[0] in a[2] and s[1] in a[1] and s[2] in a[0])
            )):
            i = i + 1
            continue
    print(i-1)
    break