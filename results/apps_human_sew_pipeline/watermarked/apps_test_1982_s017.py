for _ in range(int(input())):       
    n, k = map(int, input().split())
    if not (k&1 == n&1 and n >= k*k):     
        print("NO")                
    else:                           
        print("YES")                 