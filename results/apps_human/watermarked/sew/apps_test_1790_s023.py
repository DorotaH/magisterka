n=int(input())
a=[0]*101
for  i in  range(0, n):
    b = []
    for x in input().split():
        b.append(int(x))
    for j in range(1,len(b)):
        a[b[j]] += 1
for  i in  range(0, len(a)):
    if n==a[i]:
        print(i,end=" ")
print()
        
