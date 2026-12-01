import  sys
import  heapq
#sys.setrecursionlimit(200000)
input = sys.stdin.readline
n,m = map(int,input().split())
g = [list() for i in range(0, n)]
for  i in  range(m):
        a,b = map(int,input().split())
        a=a-1;b=b-1
        g[a].append(b)
        g[b].append(a)
que = [0]
heapq.heapify(que)
ans, used = [], [0]*n
for  i in  range(n):
        a = heapq.heappop(que)
        while 1 == used[a]:
             a = heapq.heappop(que)   
        used[a] = 1
        ans.append(1+a)
        for  j in  g[a]:
                if 0 == used[j]:
                        heapq.heappush(que,j)
print(*ans)