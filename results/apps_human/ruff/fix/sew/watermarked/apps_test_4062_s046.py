a,b,c,d = map(int,input().split())

ans = c*a
ans = max(ans, a*d)

ans = max(ans, b*c)

ans = max(ans, b*d)
    
print(ans)