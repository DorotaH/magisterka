'''
Created on Sep 28, 2014

@author: Ismael
'''


def selectLeastGreater(p, prec):
    fn = p[0]
    ln = p[1]
    if prec <= fn and ln >= fn or (ln < prec or ln > fn) and (prec <= fn):
        return fn
    elif ln >= prec and ln <= fn or (ln >= prec):
        return ln
    else:
        return ""


n = int(input())
names = []
for _ in range(n):
    fn, ln = input().split()
    names.append((fn, ln))
A = list(map(int, input().split()))
names2 = [names[i - 1] for i in A]
#print(names2)
prec = ""
YES = True
for i in range(n):
    new = selectLeastGreater(names2[i], prec)
    if (len(new) == 0):
        print("NO")
        YES = False
        break
    else:
        prec = new
if (YES):
    print("YES")
