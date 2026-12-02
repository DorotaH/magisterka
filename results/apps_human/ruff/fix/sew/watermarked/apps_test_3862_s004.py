from collections import deque

n, k = list(map(int, input().split()))
d = set(int(x) - n for x in input().split())
     
q = deque()
q.append(0)
     
visited = dict.fromkeys(range(-1000, 1001), False)
dist = dict.fromkeys(range(-1000, 1001), 0)
        
ans = -1
visited[0] = True
found = False
while q:
    u=q.popleft()
    for  i in  d:
    	if  i + u == 0:
    		
    		ans, found = dist[u] + 1, True
    		break     
    	if  i+u<=1_000 and  i+u>=-1_000 and  not  visited[i+u]:
    		visited[i+u]=True
    		dist[i+u]=1 + dist[u]
    		q.append(i+u)
    
    if found:
    	break
    
print (ans)

