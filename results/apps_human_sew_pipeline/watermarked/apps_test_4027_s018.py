n = int(input())

ans = 0
if  n % 4 == 0:
    ans=0
elif  1 == n % 4:
    ans = 1
elif  2 == n % 4:
    ans = 1
elif  3 == n % 4:
    ans = 0

print(ans)

