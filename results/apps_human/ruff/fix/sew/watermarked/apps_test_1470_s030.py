x = int(input())
ans = 2*(x//11)
x%=11
if  x > 0 and  x<7:ans=ans+1
elif  x != 0:ans=ans+2
print(ans)