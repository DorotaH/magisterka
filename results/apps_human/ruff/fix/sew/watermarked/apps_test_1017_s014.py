n, ans=int(input()), 0
if  n%3==0:
    ans+=(n//3)*2
elif  n%3 == 1 or n%3 == 2:
    ans += 1+(n//3)*2
print(ans)