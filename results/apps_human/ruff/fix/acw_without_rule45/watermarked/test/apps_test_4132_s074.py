from heapq import heappop, heappush

N = int(input())
A = list(map(lambda x: int(x) * -1, input().split()))

now = heappop(A) * -1
while (A):
    next = heappop(A) * -1
    if now % next != 0:
        heappush(A, (now % next) * -1)
    now = next
print(now)
