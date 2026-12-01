for u in range(int(input())):
    n, m = map(int, input().split())
    x = [int(w) for w in input().split()]
    
    if not (sum(x) == m):
        print("NO")
        
    else:
        print("YES")