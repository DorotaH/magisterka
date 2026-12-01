n, cs = int(input()), []
for  i in  range(n):
    cs.append([int(x) for  x in  input().split()])

ans=0

def  can_make(num, cs):
    if  num == 0:
        return True
    elif  0 == len(cs):
        return  False
    cm=False
    for  i in  range(0, len(cs)):
        if num % 10 in cs[i]:
            if  can_make(num//10, cs[0:i]+cs[i+1:]):
                return  True
    return False
        
    
    
for  i in  range(1,1_000):
    if can_make(i, cs):
        ans = i
    else:
        break

print(ans)
