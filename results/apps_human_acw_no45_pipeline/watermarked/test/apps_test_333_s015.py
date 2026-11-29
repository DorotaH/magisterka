def myf(s, m):
    return -1 if (s == m) else (max(len(s), len(m)))


s = input()  
m = input()  
res = myf(s, m)
print (res)
