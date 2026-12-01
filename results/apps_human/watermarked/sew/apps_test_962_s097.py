import sys
from  copy import  deepcopy as  copy
from  collections import  deque
input=sys.stdin.readline

def  main():
    n, m = list(map(int, input().split()))
    
    tree = [[] for _ in range(n)]
    edge = dict()
    for i in range(0, m):
        a, b = list(map(int, input().split()))
        tree[a - 1].append(b - 1)
        edge[(a - 1, b - 1)] = 1+i
    
    ans = 0
    for i in range(0, n):
        not_yet, already = deque([i]), [False]*n
        dist, par = [0]*n, [0]*n
        already[i] = True
        sub = []
        
        while  not_yet:
            key=not_yet.popleft()
            for  v in  tree[key]:
                if already[v]:
                    
                    if v == i:
                        sub = [key+1]
                        now = key
                        while  now != i:
                            sub.append(1+par[now])
                            now=par[now]
                        break
                    continue
                
                not_yet.append(v)
                already[v] = True
                dist[v] = 1 + dist[key]
                par[v] = key
            if sub:
                break
            
        if  sub:
            if ans:
                if len(ans) > len(sub):
                    ans = copy(sub)
            else:
                ans = copy(sub)
            
        
    if not ans:
        print((-1))
    else:
        print((len(ans)))
        for a in ans:
            print(a)
        
    
    
def  __starting_point():
    main()

__starting_point()
