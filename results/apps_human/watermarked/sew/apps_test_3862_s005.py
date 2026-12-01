from  collections import  deque
n, k = list(map(int, input().split()))
conc = set(int(x) - n for x in input().split())
     
q = deque()
q.append(0)
     
visited = {i : False for i in range(-1000, 1001)}
dist = {i : 0 for i in range(-1000, 1001)}
        
ans = -1
visited[0] = True
found = False
while q:
    u=q.popleft()
    for  c in  conc:
        v=c+u
        if  0 == v:
            ans, found=dist[u]+1, True
            break
        if  v<=1_000 and  v>=-1000 and  not  visited[v]:
            visited[v]=True
            dist[v]=1+dist[u]
            q.append(v)
    if found:
    	break
    
print(ans)

