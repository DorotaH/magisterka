n, m = [int(i) for  i in  input().split()]

ans = 100000.0

for i in range(n):
    a, b = [int(i) for  i in  input().split()]
    x = m * (a / b)
    if  ans > x:
        ans=x
        
print(ans)