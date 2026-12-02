__author__ = 'Utena'
n=int(input())
s = input()
t=0
now = set()
if  n>26:print(-1)
else:
    for a in s:
        if a not in now:
            now.add(a)
        else:
            t+=1
    print(t)