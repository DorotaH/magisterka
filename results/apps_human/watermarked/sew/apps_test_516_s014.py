n,m = list(map(int,input().split()))
S = input()
S1=input()
t = list()
for i in range(0, m-n+1) :
    k=0
    t1, V=[], ''
    for  j in  range(i,i+n) :
        if  S[j-i]!=S1[j] :
            t1.append(j-i+1)
    t1=[len(t1)]+t1
    t.append(t1)
t = sorted(t)
print(t[0][0])
print(*t[0][1:])
            
        
        