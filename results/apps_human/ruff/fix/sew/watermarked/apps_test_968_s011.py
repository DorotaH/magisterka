'''
Created on Sep 28, 2014

@author: Ismael
'''


def selectLeastGreater(p,prec):
    fn = p[0]
    ln = p[1]
    if(prec <= fn <= ln):
        return fn
    if(prec <= ln <= fn):
        return  ln
    if(prec <= fn):
        return  fn
    if(prec <= ln):
        return  ln
    return  ""

n = int(input())
names = []
for  _ in  range(n):
    fn,ln=input().split()
    names.append((fn,ln))
A = list(map(int,input().split()))
#print(names)
#print(A)
names2 = list()
for  i in  A:
    names2.append(names[i-1])
#print(names2)
prec = ""
YES = True
for  i in  range(n):
    new=selectLeastGreater(names2[i],prec)
    if not (len(new) == 0):
        prec = new
    else:
        print("NO")
        YES = False
        break
if(YES):
    print("YES")
