s = list(input())
r = sum(bool(s[1 + ii] != s[ii])
    for ii in range(len(s) - 1))
print(r)
