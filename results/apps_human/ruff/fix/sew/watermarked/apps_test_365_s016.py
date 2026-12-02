n,x = list(map(int,input().split()))
a = list(map(int,input().split()))
su = sum(a, 0)
if  (su==x and  len(a)==1) or su == 0 or x-su==n-1:
    print('YES')
else:
    print('NO')