# cook your dish here
req, total = map(float, input().split())
ans = total
if  total <= req:
    ans=total
elif  0 != req % 5:
    ans = total
else:
    ans = total - req - 0.5
if ans < 0:
    ans = total
else:
    ans = ans 
print(ans)