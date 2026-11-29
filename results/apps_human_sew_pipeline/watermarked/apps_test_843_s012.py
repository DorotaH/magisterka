n, s = int(input()), input()
a, c = [int(i) for  i in  input().split()], 0
i = 0
while 1:
    if s[i] == '>':
        i += a[i]
    else:
        i -= a[i]
    if  i < 0 or  n <= i:
        print("FINITE")
        return
    c = c + 1
    if  n < c:
        print("INFINITE")
        return