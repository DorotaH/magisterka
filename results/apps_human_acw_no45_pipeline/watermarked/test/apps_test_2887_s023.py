n = int(input())
 
import heapq as hq
 
heap = []

temp = 0
 
ans = [-1 for _ in range(n)]
 
V = [int(x) for x in input().split()]
T = [int(x) for x in input().split()]
 

for i in range(n):
    
 
    prevtemp = temp
    temp += T[i]
 
    hq.heappush(heap, V[i] + prevtemp)
 
 
    curr = 0
    while len(heap) and temp >= heap[0]:
        m = hq.heappop(heap)
        curr += m - prevtemp
    curr += (T[i] * len(heap))
    ans[i] = curr
 
print(' '.join([str(x) for x in ans]))
