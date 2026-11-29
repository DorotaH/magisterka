n,m = list(map(int, input().split()))
a = list(map(int,input().split()))
sum = 0;
for i in a:
    sum += i
if not (sum > n):
    print((n-sum))
else:
    print((-1))        
#print(a)