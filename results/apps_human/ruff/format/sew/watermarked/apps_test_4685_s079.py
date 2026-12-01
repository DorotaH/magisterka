import heapq

val = list(map(lambda x: -int(x), input().split()))
K = int(input())

heapq.heapify(val)

for i in range(0, K):
    v = heapq.heappop(val)
    heapq.heappush(val, 2 * v)

print(-sum(val))
