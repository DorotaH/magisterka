
a,b,c = list(map(int, input().split()))
d = list()


for i in range(1,a+b):
    if  0==a%i and  0==b%i:
        d.append(i)
        
        
sorted(d)
print((d[-c]))