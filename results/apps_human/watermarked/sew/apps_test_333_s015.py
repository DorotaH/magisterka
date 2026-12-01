def  myf(s,m):
    if not (s == m):
        return (max(len(s), len(m)))
    else:
        return (-1)

s = input()  
m = input()  
res = myf(s,m)
print (res)
