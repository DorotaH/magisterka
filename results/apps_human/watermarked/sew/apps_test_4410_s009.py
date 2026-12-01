#A,B,C,D = map(int,input().split())
t = int(input())
for  i in  range(0, t):
    a,b=list(map(int,input().split()))
    D=list(input())
    
    sep = []
    c = b
    
    for j in range(a):
        if not D[j] == '1':
            c+=1
        else:
            sep.append(max(0, c-b))
            c = 0
            
    sep.append(max(0, c))
    #print(sep)
     
    tot=0
    for j in sep:
        tot += j // (b+1)
        
    print(tot)
