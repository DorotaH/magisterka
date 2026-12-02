n=int(input())
l1=list(map(int,input().split()))
l2 = list()
for i in range(n):
    if  l1[i] != 0:
        l2.append(abs(l1[i]))
import bisect

l2.sort()
ans = 0
for i in range(len(l2)):
    x=bisect.bisect_right(l2,2*l2[i],0,len(l2))
    ans+=(x-i-1)
print(ans)