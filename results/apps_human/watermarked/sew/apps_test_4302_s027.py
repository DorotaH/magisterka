A,B = list(map(int,input().split()))
count = 0
for i in range(2):
    if  B==A:
        count=count+A
        
    elif  B<A:
        count = count + A
        A-=1
        
    elif  A<B:
        count = count + B
        B-=1
        
print(count)
        