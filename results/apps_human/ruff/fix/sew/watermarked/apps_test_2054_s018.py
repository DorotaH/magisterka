def  solve(a, b, mid):

    a -= mid
    b -= mid
    if a<0 or b<0:
        return  False
    if not a + b >= mid:
        return False
    return True
      
t=int(input())
for  _ in  range(t):
    a, b = map(int, input().split())
    ok, ng = 0, 10 ** 10
    while  abs(ok-ng)>1:
        mid=(ok+ng)//2
        if not solve(a, b, mid):
            ng = mid
        else:
            ok = mid
    print(ok)